"""Co-book protocol preparation and a supplied three-address wire execution."""

from collections.abc import Callable, Mapping
from itertools import product
from typing import NamedTuple

from pmk_cycle import PERIOD, Service
from pmk_glued_crossing import carrier_frame
from pmk_protocol_dispatch import ProtocolSite, Site
from pmk_static_flip import class_restricted_service_word, fixed_flip_carriers
from pmk_vacancy_preparation import (
    PROTOCOL_IDLE_TICKS, PreparedProtocolDispatch, ProtocolTick, protocol_cycle_schedule,
    run_prepared_protocol_cycle,
)
from pmk_wire_schedule import _wall_class


COLOUR_LABEL_READ_REGISTERS = frozenset({'channel labels', 'colour staging'})


class WireService(NamedTuple):
    label: Service
    operation: str
    registers: frozenset[str]


class SharedProtocolTick(NamedTuple):
    tick: int
    label: Service | None
    wire: WireService | None
    protocol: ProtocolTick
    fixed_colour_indices: frozenset[int] | None = None
    service_operation: str | None = None


class StaticReadBank(NamedTuple):
    """A supplied attachment to a static-wall bank during the read window."""

    register: str
    glue_class: int


def fixed_static_colour_indices(tick: int, glue_class: int) -> frozenset[int]:
    """Translate the booked root's fixed carriers to signed amplitude indices."""
    start = 10
    for pulse in class_restricted_service_word():
        end = start + pulse.half_quarters // 2
        if start <= tick < end:
            fixed = fixed_flip_carriers(pulse, glue_class=glue_class)
            return frozenset(index for index in range(8)
                             if tuple(x + 2 for x in carrier_frame(glue_class - 1, index)) in fixed)
        start = end
    raise ValueError(f'Tick {tick} is outside the shared static flip.')


def three_address_label_tables() -> tuple[dict[int, Service], dict[int, Service]]:
    """Return the existing fixed-mode match and moved-mode bypass tables."""
    assigned = {tick: Service(0, 0, 2 * i) for i, tick in enumerate(range(19, 27, 2))}
    assigned.update({tick: Service(1, 0, 7 - 2 * i) for i, tick in enumerate(range(34, 42, 2))})
    assigned.update({28: Service(0, 0, 1), 30: Service(1, 0, 0)})
    assigned.update(zip(range(10, 18), (
        Service(0, 0, 5), Service(0, 0, 3), Service(0, 1, 0), Service(0, 1, 2),
        Service(1, 1, 0), Service(0, 0, 7), Service(0, 1, 1), Service(0, 1, 3),
    ), strict=True))
    services = {Service(*values) for values in product(range(2), range(2), range(8))}
    phases = set(range(PERIOD)) - PROTOCOL_IDLE_TICKS - assigned.keys()
    matched = assigned | dict(zip(sorted(phases), sorted(services - set(assigned.values())), strict=True))
    bypass = matched | {12: matched[16], 13: matched[17], 14: matched[35],
                        16: matched[12], 17: matched[13], 35: matched[14]}
    return matched, bypass


def book_shared_protocol_cycle(
    wires: Mapping[int, WireService], protocol_registers: Mapping[str, frozenset[str]],
    *, static_reads: Mapping[int, StaticReadBank] | None = None,
    colour_read_service: bool = False,
) -> tuple[SharedProtocolTick, ...]:
    """Book a labelled service per active tick, with optional phase-driven root work."""
    protocol = protocol_cycle_schedule()
    static_reads = {} if static_reads is None else static_reads
    active = {slot.tick for slot in protocol if slot.service is not None}
    labels = {Service(*values) for values in product(range(2), range(2), range(8))}
    if wires.keys() != active or {service.label for service in wires.values()} != labels:
        raise ValueError('The wire booking must use all 32 labels and the common idle ticks.')
    if not static_reads.keys() <= active:
        raise ValueError('Static colour reads require active ticks.')

    shared = []
    for slot in protocol:
        wire = wires.get(slot.tick)
        fixed = None
        service_operation = None
        if wire is not None:
            service_operation = wire.operation
            resources = protocol_registers.get(slot.operation)
            if not wire.registers or not resources:
                raise ValueError(f'Register ownership is required at tick {slot.tick}.')
            overlap = wire.registers & resources
            bank = static_reads.get(slot.tick)
            if bank is not None:
                if (overlap != {bank.register} or wire.operation != 'static_flip' or slot.operation != 'colour_read'
                        or slot.channel.active or bank.glue_class not in (1, 3)):
                    raise ValueError(f'Tick {slot.tick} requires a compatible static-wall colour read bank.')
                fixed = fixed_static_colour_indices(slot.tick, bank.glue_class)
            elif overlap:
                raise ValueError(f'The wire and protocol operations share a register at tick {slot.tick}.')
            if colour_read_service and wire.operation == 'static_flip' and slot.operation == 'colour_read':
                if resources != COLOUR_LABEL_READ_REGISTERS or bank is not None:
                    raise ValueError(f'Tick {slot.tick} needs independent colour-label access for the read service.')
                # Refresh.label accounts for this booking. Physical typed
                # landings under TickRegistration are a separate question.
                service_operation = slot.operation
        shared.append(SharedProtocolTick(slot.tick, wire.label if wire is not None else None, wire, slot, fixed,
                                         service_operation))
    return tuple(shared)


def _static_read_conflict(
    state: Mapping[Site, ProtocolSite[complex]], slot: ProtocolTick, bank: StaticReadBank, fixed: frozenset[int],
) -> str | None:
    # VacancyPreparation acts within each channel and signed amplitude index.
    for cell in state.values():
        packet = cell.packets.get(slot.channel)
        if packet is None:
            continue
        if _wall_class(packet.wire.generation, packet.wire.active) != bank.glue_class:
            return 'The colour packet has the wrong bank class'
        if any(amplitude and index not in fixed for index, amplitude in packet.amplitudes.items()):
            return 'The colour read includes a root-moved mode'
    return None


def run_shared_protocol_cycle(
    state: Mapping[Site, ProtocolSite[complex]], forward: Mapping[Site, Site], *, colour_exchange: tuple[int, int],
    wires: Mapping[int, WireService], protocol_registers: Mapping[str, frozenset[str]],
    advance_wire: Callable[[SharedProtocolTick], None],
    static_reads: Mapping[int, StaticReadBank] | None = None,
    available_static_bank: StaticReadBank | None = None,
    colour_read_service: bool = False,
) -> tuple[PreparedProtocolDispatch[Site], tuple[SharedProtocolTick, ...]]:
    """Execute the protocol and a supplied wire service on each booked tick.

    The caller supplies the actual wire operation and the register allocation.
    Automatic sharing uses the input's existing carrier support and falls back
    to the separate read allocation. It adds no placement pulse or measurement.
    When colour_read_service is enabled, the read owns the existing service
    label during the static flip and the root still runs in the wire callback.
    """
    if available_static_bank is not None:
        if static_reads is not None:
            raise ValueError('Choose automatic or explicit static read booking.')
        bank = available_static_bank
        if bank.glue_class not in (1, 3) or bank.register not in protocol_registers.get('colour_read', ()):
            raise ValueError('Automatic sharing requires a compatible static colour read register.')
        # Preserve the supplied separate-bank booking for every ineligible read.
        book_shared_protocol_cycle(wires, protocol_registers)
        static_reads = {}
        wires = dict(wires)
        for slot in protocol_cycle_schedule():
            if slot.operation != 'colour_read' or slot.channel.active or wires[slot.tick].operation != 'static_flip':
                continue
            fixed = fixed_static_colour_indices(slot.tick, bank.glue_class)
            if _static_read_conflict(state, slot, bank, fixed) is None:
                static_reads[slot.tick] = bank
                wire = wires[slot.tick]
                wires[slot.tick] = wire._replace(registers=wire.registers | {bank.register})
    schedule = book_shared_protocol_cycle(wires, protocol_registers, static_reads=static_reads,
                                          colour_read_service=colour_read_service)

    for tick, bank in ({} if static_reads is None else static_reads).items():
        slot = schedule[tick]
        conflict = _static_read_conflict(state, slot.protocol, bank, slot.fixed_colour_indices)
        if conflict:
            raise ValueError(f'{conflict} at tick {tick}.')

    result, _ = run_prepared_protocol_cycle(
        state, forward, colour_exchange=colour_exchange, on_service=lambda slot: advance_wire(schedule[slot.tick]),
    )
    return result, schedule
