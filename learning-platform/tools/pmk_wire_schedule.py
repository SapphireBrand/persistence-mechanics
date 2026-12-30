"""Serial WireSchedule template and selected wire operations from Lean.

Bookings use absolute ticks. The additional pre-crossing read constraint
is enabled by default for the standalone macro. The macro executes encoded
crossing and charge-record rules. The caller can supply physical admission
and handlers for actions beyond these encoded rules.
"""

from collections.abc import Callable, Mapping, Sequence
from math import sqrt
from typing import Literal, NamedTuple, TypeVar

from pmk_actual_root_repair import Carrier, GLUE_CLASS_CARRIERS, transport_reference_seed
from pmk_companion_bank import CompanionBank, prepare_companion_bank
from pmk_cycle import Service
from pmk_flavor_crossing import flavor_rotation_matrix, rotate_flavor_amplitudes
from pmk_glued_crossing import (
    COMPACT_SWAP_LAYERS, Point, carrier_frame, compact_swap_state, cross_glued_pair, parallel_swap_state,
    fused_address_zero_word, reflect_pair, serial_swap_state,
)
from pmk_heavy_record_writer import (
    ChargeVisit, Record, Wire, controlled_insertion, position_from_doublet, write_position_record, write_sector_record,
)
from pmk_interference_readout import InterferenceReadout, interference_ports, interference_readout, squared_amplitude_norm
from pmk_open_reference_flow import ReferenceRenewal, RenewedReference, renew_reference
from pmk_record_transport import record_transport_tick
from pmk_static_flip import apply_flip_pulse, apply_shared_flip_pulse, class_restricted_service_word, static_flip, static_flip_program
from pmk_two_site_handoff import handoff_carrier_class


Amplitude = TypeVar('Amplitude')
Branch = Literal['carrier', 'plus', 'minus', 'recorded']
Protocol = Literal['neutral', 'electron', 'up', 'down']
DoubletRead = tuple[InterferenceReadout[int], InterferenceReadout[int]]
_PHASE_INDEX = {'neutral': 0, 'electron': 1, 'up': 2, 'down': 3}
# ChannelOccupancy.hyperchargeThirds for the active and static walls.
_HYPERCHARGE_THIRDS = {
    'neutral': (-3, 0), 'electron': (-3, -6), 'up': (1, 4), 'down': (1, -2),
}
_QUARTER_PHASE = complex(1, 1) / sqrt(2)
_VACANCY_PHASES = (1, _QUARTER_PHASE, 1j, -_QUARTER_PHASE.conjugate(),
                   -1, -_QUARTER_PHASE, -1j, _QUARTER_PHASE.conjugate())
_NATIVE_WRITER = {'position', 'sector', 'reference_flip'}
_NODE_LEGS = {'node_enter', 'node_leave'}
_LEPTON_DOUBLET = ('electron', 'neutral')
_QUARK_DOUBLET = ('down', 'up')
_FUSED_FLIP_WORD = class_restricted_service_word()
_FUSED_STATIC = tuple(f'fused_static_{i}' for i in range(1, 5))
_FUSED_CROSSING = tuple(f'fused_crossing_{i}' for i in range(1, 6))
_FUSED_REFERENCE = tuple(f'fused_reference_{i}' for i in range(1, 5))
_FUSED_RETURN = tuple(f'fused_return_{i}' for i in range(1, 5))
_FUSED_PULSES = _FUSED_STATIC + _FUSED_CROSSING + _FUSED_REFERENCE
_FUSED_ORDER = ('position', 'sector') + _FUSED_PULSES + ('record_export',)
_FUSED_BYPASS_LOOP_ORDER = (
    ('position', 'sector') + _FUSED_STATIC + _FUSED_CROSSING[:4] + ('record_export',) + _FUSED_RETURN
)
_FUSED_EXPORT_LOOP_ORDER = ('position', 'sector') + _FUSED_STATIC + _FUSED_REFERENCE + ('record_export',)
_FUSED_SHARED_FLIP_ORDER = ('position', 'sector') + _FUSED_STATIC + ('record_export',)
_BRANCH = {
    'static_flip': 'carrier', 'gapped_crossing': 'carrier',
    'gapped_return': 'carrier',
    'reference_flip': 'recorded', 'glued_crossing': 'recorded',
    'doublet': 'recorded', 'charged_current': 'recorded',
    'position': 'recorded', 'sector': 'recorded', 'offset': 'recorded',
    'match_first': 'plus', 'match_second': 'plus',
    **dict.fromkeys(_FUSED_STATIC + _FUSED_CROSSING + _FUSED_RETURN, 'carrier'),
    **dict.fromkeys(_FUSED_REFERENCE, 'recorded'),
}
_ANY_BRANCH = {'node_enter', 'node_leave', 'reference_renewal', 'bank_setup', 'record_export', 'vacancy_probe'}
_PREDECESSORS = {
    'gapped_crossing': ('static_flip',),
    'reference_flip': ('gapped_crossing', 'sector'),
    'glued_crossing': ('sector',),
    'node_enter': ('gapped_crossing',),
    'node_leave': ('node_enter',),
    'gapped_return': ('node_leave',),
    'charged_current': ('doublet',),
    'sector': ('position',),
    'match_second': ('match_first',),
    'offset': ('match_second',),
}


class Booking(NamedTuple):
    event: str
    start: int
    branch: Branch
    registered: bool = False


FUSED_ADDRESS_ZERO_BOOKINGS = tuple(
    Booking(event, start, _BRANCH.get(event, 'recorded'))
    for event, start in zip(_FUSED_ORDER, (0, 2, 4, 6, 10, 13, 16, 19, 21, 23, 25, 28, 30, 34, 37, 40), strict=True)
)

FUSED_ADDRESS_ZERO_BYPASS_LOOP_BOOKINGS = tuple(
    Booking(event, start, _BRANCH.get(event, 'recorded'))
    for event, start in zip(_FUSED_BYPASS_LOOP_ORDER,
                            (0, 2, 4, 6, 10, 13, 16, 19, 21, 23, 28, 34, 36, 38, 40), strict=True)
)

FUSED_ADDRESS_ZERO_EXPORT_LOOP_BOOKINGS = tuple(
    Booking(event, start, _BRANCH.get(event, 'recorded'))
    for event, start in zip(_FUSED_EXPORT_LOOP_ORDER, (0, 2, 4, 6, 10, 13, 28, 30, 34, 37, 40), strict=True)
)

FUSED_ADDRESS_ZERO_SHARED_FLIP_BOOKINGS = tuple(
    Booking(event, start, _BRANCH.get(event, 'recorded'))
    for event, start in zip(_FUSED_SHARED_FLIP_ORDER, (0, 2, 10, 11, 12, 15, 40), strict=True)
)


class WireLabel(NamedTuple):
    generation: int
    protocol: Protocol
    active: bool
    signed_axis: int


class CarrierBank(NamedTuple):
    glue_class: int
    amplitudes: dict[Carrier, complex]


class ChargedCurrentPulse(NamedTuple):
    exit_axis: int
    mixing_amplitude: complex
    parent_amplitude: complex = 1
    final_amplitude: complex = 0


class ChargedCurrentResult(NamedTuple):
    daughter: WireLabel
    exit_axis: int
    emitted: Protocol
    emitted_anti_of: Protocol
    parent_amplitude: complex
    final_amplitude: complex


class OffsetTrigger(NamedTuple):
    detuning: complex
    couplings: tuple[complex, complex, complex]
    epsilon: complex
    weak_mixing_amplitude: complex | None = None


class OffsetResult(NamedTuple):
    epsilon: complex
    wall: tuple[tuple[complex, complex, complex], ...]


class PreparedRecordBanks(NamedTuple):
    position: CompanionBank
    sector: CompanionBank


class FusedRouteRecord(NamedTuple):
    """Route metadata for a canceled crossing and return."""

    record: Record
    route: Literal['matched', 'bypass']


class RecordExport(NamedTuple):
    outgoing: Record | FusedRouteRecord
    buffer: tuple[Record | FusedRouteRecord, ...]


class WireRecords(NamedTuple):
    doublet: DoubletRead | None = None
    match_first: InterferenceReadout[int] | None = None
    match_second: InterferenceReadout[int] | None = None
    selected: bool = False
    position_visit: ChargeVisit | None = None
    sector_visit: ChargeVisit | None = None
    heavy_record: Record | None = None
    vacancy_probe: InterferenceReadout[int] | None = None
    static_amplitudes: dict[Carrier, complex] | None = None
    node_bank: CarrierBank | None = None
    charged_current: ChargedCurrentResult | None = None
    offset: OffsetResult | None = None
    record_banks: PreparedRecordBanks | None = None
    record_export: RecordExport | None = None
    renewed_reference: RenewedReference | None = None
    crossing_state: dict[Point, complex] | None = None
    reference_amplitudes: dict[Carrier, complex] | None = None


class FreshRecord(NamedTuple):
    position_seed: Carrier
    sector_seed: Carrier
    selected: Record
    colour_reference: bool = True


class ReferenceNodeHandoff(NamedTuple):
    amplitudes: Mapping[Carrier, complex]
    carrier_map: Mapping[Carrier, Carrier]


class WireStep(NamedTuple):
    booking: Booking
    end: int
    wire: WireLabel
    records: WireRecords
    executed: bool = True


Control = Callable[[WireLabel, WireRecords], WireLabel]


def validate_wire_schedule(
    bookings: Sequence[Booking], *, address: int, horizon: int, quarter_ticks: int,
    short_flip: bool, charged_current: bool, other_ticks: Mapping[str, int],
    reads_before_crossing: bool = True, admits: Callable[[Sequence[Booking]], bool] | None = None,
    compact_gapped: bool = False,
    class_restricted_static: bool = False, class_restricted_reference: bool = False, serial_swap: bool = False,
    fused_address_zero: bool = False,
    share_fused_flip: bool = False,
) -> tuple[tuple[Booking, int], ...]:
    """Validate the serial template and return bookings with exclusive ends."""
    long_flip = not (short_flip or fused_address_zero) and (
        not class_restricted_static or (address == 0 and not class_restricted_reference)
    )
    if address not in range(3) or horizon <= 0 or quarter_ticks <= 0 or (long_flip and quarter_ticks % 2):
        raise ValueError('Invalid address, horizon, or quarter clock for the chosen flip.')
    if class_restricted_reference and address != 0:
        raise ValueError('The class-restricted reference flip is only available at address zero.')
    if fused_address_zero and (address != 0 or compact_gapped or charged_current):
        raise ValueError('The fused address-zero route uses its own native pulse bookings.')
    if share_fused_flip and not fused_address_zero:
        raise ValueError('Sharing the static and reference flips requires the fused address-zero route.')
    required = {'static_flip', 'gapped_crossing'}
    required.update(('reference_flip', 'position', 'sector') if address == 0 else ('node_enter', 'node_leave'))
    if address == 2:
        required.update(('match_first', 'match_second', 'offset'))
    if charged_current:
        required.update(('doublet', 'charged_current'))
    allowed = required | {'reference_renewal', 'vacancy_probe'}
    if address == 0:
        allowed.update(('glued_crossing', 'bank_setup', 'record_export'))
    else:
        # Standalone closure experiment. Lean's template does not book the
        # adjoint leg or choose a firing time for it.
        allowed.add('gapped_return')

    flip_ticks = sum(pulse.half_quarters for pulse in static_flip_program(short_flip)) * quarter_ticks // 2
    fixed_ticks = dict.fromkeys(('static_flip', 'reference_flip'), flip_ticks)
    if class_restricted_static or class_restricted_reference:
        word = static_flip_program(short_flip, class_restricted=True)
        restricted_ticks = sum(pulse.half_quarters for pulse in word) * quarter_ticks // 2
        if class_restricted_static:
            fixed_ticks['static_flip'] = restricted_ticks
        if class_restricted_reference:
            fixed_ticks['reference_flip'] = restricted_ticks
    fixed_ticks.update(dict.fromkeys(('gapped_crossing', 'glued_crossing', 'gapped_return'), 12 * quarter_ticks))
    if fused_address_zero:
        events = {booking.event for booking in bookings}
        if share_fused_flip:
            fused_order = _FUSED_SHARED_FLIP_ORDER
        elif events.intersection(_FUSED_RETURN):
            fused_order = _FUSED_BYPASS_LOOP_ORDER
        elif events.intersection(_FUSED_CROSSING):
            fused_order = _FUSED_ORDER
        else:
            fused_order = _FUSED_EXPORT_LOOP_ORDER
        required = allowed = set(fused_order)
        for events in (_FUSED_STATIC, _FUSED_REFERENCE):
            fixed_ticks.update({event: pulse.half_quarters * quarter_ticks // 2
                                for event, pulse in zip(events, _FUSED_FLIP_WORD, strict=True)})
        fixed_ticks.update(dict.fromkeys(_FUSED_CROSSING + _FUSED_RETURN, 2 * quarter_ticks))
    ordered = sorted(bookings, key=lambda booking: booking.start)
    by_event = {booking.event: booking for booking in ordered}
    if len(by_event) != len(ordered) or not required <= by_event.keys() or not by_event.keys() <= allowed:
        raise ValueError('Bookings must include each required event once and only use events allowed at this address.')
    if serial_swap and not compact_gapped:
        raise ValueError('The fixed serial swap requires compact gapped mode.')
    if compact_gapped:
        if 'gapped_return' not in by_event:
            raise ValueError('A compact gapped crossing needs a booked inverse return.')
        slots = 4 if serial_swap else COMPACT_SWAP_LAYERS
        fixed_ticks.update(dict.fromkeys(('gapped_crossing', 'gapped_return'), 2 * slots * quarter_ticks))
    ends = {}
    for booking in ordered:
        event, start, branch, _ = booking
        ticks = fixed_ticks.get(event, other_ticks.get(event, 0))
        if not isinstance(start, int) or not isinstance(ticks, int) or start < 0 or ticks <= 0 or start + ticks > horizon:
            raise ValueError(f'{event} must have a positive duration and fit within the horizon.')
        if branch not in ('carrier', 'plus', 'minus', 'recorded') or (
            event not in _ANY_BRANCH and branch != _BRANCH[event]
        ):
            raise ValueError(f'{event} has the wrong live branch.')
        ends[event] = start + ticks

    for booking in ordered:
        event = booking.event
        predecessors = _PREDECESSORS.get(event, ())
        if fused_address_zero and event != 'position':
            predecessors = (fused_order[fused_order.index(event) - 1],)
        if event == 'position' and 'bank_setup' in by_event:
            predecessors += ('bank_setup',)
        if event == 'record_export':
            predecessors += tuple(name for name in ('reference_flip', 'glued_crossing') if name in by_event)
        if event == 'gapped_crossing' and reads_before_crossing:
            predecessors += tuple(name for name in ('doublet', 'match_second') if name in by_event)
        if event == 'gapped_crossing' and compact_gapped and address == 2:
            predecessors += ('offset',)
        for previous in predecessors:
            if previous not in ends or ends[previous] > booking.start:
                raise ValueError(f'{previous} must finish before {event}.')
    if any(ends[first.event] > second.start for first, second in zip(ordered, ordered[1:])):
        raise ValueError('Serial wire bookings cannot overlap.')
    if admits is not None and not admits(bookings):
        raise ValueError('The supplied admission predicate rejected the wire schedule.')
    return tuple((booking, ends[booking.event]) for booking in ordered)


def gapped_crossing(label: WireLabel) -> WireLabel:
    """Execute GappedGluedCrossing.runGappedCrossing_encode on a static label."""
    if label.active:
        raise ValueError('The forward gapped crossing requires a static input.')
    return label._replace(generation=(label.generation + 2) % 3, active=True,
                          signed_axis=(label.signed_axis + 4) % 8)


def undo_gapped_crossing(label: WireLabel) -> WireLabel:
    """Restore the static label from the crossing's active output."""
    if not label.active:
        raise ValueError('The inverse gapped crossing requires an active input.')
    return label._replace(generation=(label.generation - 2) % 3, active=False,
                          signed_axis=(label.signed_axis - 4) % 8)


def _wall_class(generation: int, active: bool) -> int:
    """GenerationWalls.omitted with the Python carrier classes numbered from 1."""
    return (generation + (-1 if active else 1)) % 3 + 1


def wire_hypercharge_thirds(protocol: Protocol, active: bool) -> int:
    """Lean's ChannelOccupancy charge in thirds for the given wall and protocol."""
    active_charge, static_charge = _HYPERCHARGE_THIRDS[protocol]
    return active_charge if active else static_charge


def _service_read_candidates(
    glue_class: int, wires: Mapping[int, WireLabel], reads: Mapping[int, WireRecords],
) -> set[int]:
    return {address for address, wire in wires.items() if address in reads
            and reads[address].doublet is not None and _wall_class(wire.generation, wire.active) == glue_class}


def read_service_owner(glue_class: int, wires: Mapping[int, WireLabel], reads: Mapping[int, WireRecords]) -> int:
    """Test ownership by completed, address-tagged reads for a carrier class.

    A completed sector writer has priority among class-compatible doublet
    visits. The sector bits retain their charge meaning. The caller supplies
    the records available before the service tick and retains their tags.
    """
    eligible = _service_read_candidates(glue_class, wires, reads)
    completed = {address for address in eligible if reads[address].sector_visit is not None
                 and reads[address].heavy_record is not None}
    candidates = completed or eligible
    if len(candidates) != 1:
        raise ValueError('The completed reads do not select a unique service owner.')
    return next(iter(candidates))


def record_gated_service_owner(
    glue_class: int, wires: Mapping[int, WireLabel], reads: Mapping[int, WireRecords], selected: Record,
) -> int | None:
    """Use the direct controlled-flip guard to resolve an otherwise shared service.

    This reuses the guard as a dispatch policy. A closed guard leaves a
    shared service as an identity. Checking the guard does not flip the wire.
    """
    eligible = _service_read_candidates(glue_class, wires, reads)
    if len(eligible) == 1:
        return next(iter(eligible))
    for address in eligible:
        records = reads[address]
        if records.sector_visit is not None and records.heavy_record is not None:
            label = wires[address]
            wire = Wire(address, label.active, label.signed_axis, 0)
            if controlled_insertion(wire, records.heavy_record, selected) != wire:
                return address
    return None


def record_service_label(
    tick: int, record: Record | None, selected: Record, *, matched: Mapping[int, Service], bypass: Mapping[int, Service],
) -> Service | None:
    """Read a supplied service table without consuming the branch record.

    A common phase needs no record. A phase whose labels differ must wait
    for the sector writer to publish the completed record.
    """
    match_label, bypass_label = matched.get(tick), bypass.get(tick)
    if match_label == bypass_label:
        return match_label
    if record is None:
        raise ValueError('A differing service label requires a completed record.')
    return match_label if record == selected else bypass_label


def _compact_gapped_crossing(label: WireLabel, *, reverse: bool) -> WireLabel:
    # The active node work sees the same wall and glue class. Its native
    # operations do not read the signed-axis parity, so that pulse pair can
    # be moved to the inverse parity pair and canceled.
    full = undo_gapped_crossing(label) if reverse else gapped_crossing(label)
    return full._replace(signed_axis=label.signed_axis)


def glued_crossing(label: WireLabel, *, colour: int | None = None) -> WireLabel:
    """Run the glued root word on a wire label and reverse it on the active wall."""
    source = _wall_class(label.generation, label.active) - 1
    destination = _wall_class(label.generation, not label.active) - 1
    carrier = carrier_frame(source, label.signed_axis)
    channel_index = _PHASE_INDEX[label.protocol]
    if colour is not None:
        if label.protocol not in _QUARK_DOUBLET or colour not in range(3):
            raise ValueError('An explicit colour 0–2 requires an up or down wire.')
        channel_index += 2 * colour
    channel = carrier_frame(source, channel_index)
    point = channel + carrier if label.active else carrier + channel
    crossed = cross_glued_pair(point, reverse=label.active)
    frame = tuple(carrier_frame(destination, index) for index in range(8))
    crossed_carrier = crossed[:4] if label.active else crossed[4:]
    # The reduced 'neutral' label covers the static neutral slot and the
    # active neutrino channel, the two endpoints of runCrossing_neutral.
    return label._replace(active=not label.active, signed_axis=frame.index(crossed_carrier))


def glued_crossing_amplitudes(
    wire: WireLabel, amplitudes: Mapping[int, Amplitude], *, colour: int | None = None,
) -> tuple[WireLabel, dict[int, Amplitude]]:
    """Carry a coherent bank in one fixed channel through the glued crossing."""
    if wire.generation not in range(3) or wire.signed_axis not in range(8):
        raise ValueError('Expected a placed generation 0–2 and signed carrier index 0–7.')
    if any(index not in range(8) for index in amplitudes):
        raise ValueError('Expected amplitude carrier indices 0–7.')
    crossed = glued_crossing(wire, colour=colour)
    carried = {glued_crossing(wire._replace(signed_axis=index), colour=colour).signed_axis: amplitude
               for index, amplitude in amplitudes.items()}
    return crossed, carried


def shared_doublet_read(labels: Mapping[int, WireLabel]) -> dict[int, DoubletRead]:
    """Read both wall populations in one splitter, with separate address and wall tags."""
    live = {(address, wall): phase for address, label in labels.items()
            for wall, phase in enumerate((1j, 1j ** (2 * _PHASE_INDEX[label.protocol])))}
    plus, minus = interference_ports(dict.fromkeys(live, 1), live)

    def wall_read(address: int, wall: int) -> InterferenceReadout[int]:
        a, b = plus[address, wall], minus[address, wall]
        return InterferenceReadout({0: a}, {0: b}, squared_amplitude_norm((a,)), squared_amplitude_norm((b,)))

    return {address: (wall_read(address, 0), wall_read(address, 1)) for address in labels}


def shared_charged_current(
    labels: Mapping[int, WireLabel], doublets: Mapping[int, DoubletRead],
    pulses: Mapping[int, ChargedCurrentPulse],
) -> dict[int, ChargedCurrentResult]:
    """Apply one common weak rotation to separate address-tagged parent/final ports."""
    if labels.keys() != pulses.keys() or not labels.keys() <= doublets.keys():
        raise ValueError('Each charged-current route needs its own completed doublet read and pulse inputs.')
    if any(pulse.exit_axis not in range(4) for pulse in pulses.values()):
        raise ValueError('The charged-current exit axis must be 0 (lepton) or 1–3 (quark colors).')
    mixing = {pulse.mixing_amplitude for pulse in pulses.values()}
    if len(mixing) > 1:
        raise ValueError('Shared charged current requires a common mixing amplitude.')
    if not mixing:
        return {}
    parent, final = rotate_flavor_amplitudes(
        {address: pulse.parent_amplitude for address, pulse in pulses.items()},
        {address: pulse.final_amplitude for address, pulse in pulses.items()}, mixing.pop(),
    )
    return {address: _charged_current_result(label, doublets[address], pulses[address].exit_axis,
                                             parent[address], final[address]) for address, label in labels.items()}


def _charged_current_result(
    label: WireLabel, doublet: DoubletRead, exit_axis: int, parent: complex, final: complex,
) -> ChargedCurrentResult:
    """Attach the sign-selected final channel to the two rotated amplitudes."""
    _, static_read = doublet
    # EventRequirements.full_reads_both: the static minus flag is the
    # lower doublet member. The active read completes the visit but is sign blind.
    positive = static_read.plus_probability == 1
    parent_doublet = _LEPTON_DOUBLET if label.protocol in _LEPTON_DOUBLET else _QUARK_DOUBLET
    if label.protocol != parent_doublet[positive]:
        raise ValueError('The charged-current parent does not match the stored doublet position.')
    daughter = label._replace(protocol=parent_doublet[not positive])
    emitted_doublet = _LEPTON_DOUBLET if exit_axis == 0 else _QUARK_DOUBLET
    # FinalChannels.pairs: all four exit axes use the parent's sign, and
    # the emitted antiparticle comes from the opposite sign on that same axis.
    return ChargedCurrentResult(daughter, exit_axis, emitted_doublet[positive],
                                emitted_doublet[not positive], parent, final)


def _apply_offset(trigger: OffsetTrigger) -> OffsetResult:
    """Apply ChargedInsertion.flip to the selected static generation-two leg."""
    delta = trigger.detuning
    k0, k1, k2 = trigger.couplings
    epsilon = trigger.epsilon
    if trigger.weak_mixing_amplitude is not None:
        # The caller can supply a weak pulse and a scale from its transition
        # port to epsilon. Lean takes the resulting epsilon as an input.
        _, (transfer, _) = flavor_rotation_matrix(trigger.weak_mixing_amplitude)
        epsilon *= transfer
    return OffsetResult(epsilon, ((delta, 0j, k2), (k0, delta, 0j), (0j, k1, delta + epsilon)))


def wire_schedule(
    label: WireLabel, bookings: Sequence[Booking], *, address: int, horizon: int, quarter_ticks: int,
    short_flip: bool, charged_current: bool, other_ticks: Mapping[str, int],
    target: Protocol, controls: Mapping[str, Control] | None = None,
    fresh_record: FreshRecord | None = None, static_amplitudes: Mapping[Carrier, complex] | None = None,
    reference_amplitudes: Mapping[Carrier, complex] | None = None,
    position_doublet: DoubletRead | None = None,
    reference_node: ReferenceNodeHandoff | None = None,
    charged_current_pulse: ChargedCurrentPulse | None = None,
    offset_trigger: OffsetTrigger | None = None,
    export_buffer: tuple[Record | FusedRouteRecord, ...] = (),
    reference_renewal: ReferenceRenewal | None = None,
    reads_before_crossing: bool = True,
    admits: Callable[[Sequence[Booking]], bool] | None = None,
    compact_gapped: bool = False,
    crossing_state: Mapping[Point, complex] | None = None,
    parallel_swap: bool = False,
    class_restricted_static: bool = False, class_restricted_reference: bool = False, serial_swap: bool = False,
    fused_address_zero: bool = False,
    share_fused_flip: bool = False,
) -> tuple[WireStep, ...]:
    """Run the booked controls and retain the comparison outputs in the trace.

    Supplied handlers can replace the charge visits, reference flip, or vacancy
    probe. Each native record consumer requires the preceding native writer.
    The native static flip takes a carrier bank and retains its result in the
    trace alongside the separately encoded wire label.
    The native node legs take a separate traveling bank and a supplied carrier
    bijection. They hand off to the other class at the booked address and back.
    An optional gapped_return booking after node leave applies the inverse
    crossing to the encoded wire. The experiment budgets the forward duration.
    Compact mode cancels the parity pair across native axis-independent work
    and reserves two controlled reflection layers per direction. An optional
    crossing state carries coherent amplitudes for a fixed protocol channel.
    In compact mode, parallel_swap substitutes two fixed simultaneous pairs
    at the same budget. The availability of paired pulses is a model input.
    The serial_swap option instead books four fixed half-pulses per direction.
    The class-restricted static word is available on vector and conjugate-spinor banks.
    The same word can run on a supplied reference bank when the reference flip fires.
    The fused address-zero route exposes the completed wire exchange at the end
    of its pulse bookings. It takes a fixed protocol channel and an active-wall
    reference bank in the conjugate-spinor class.
    The fused bypass loop books the inverse after export and requires a nonmatching record.
    The fused export loop cancels the crossing and inverse across the FIFO shift.
    Its export carries the stored record and route tag, with no intermediate
    wire observation or registration for the canceled crossing.
    The shared-flip booking acts on the tagged reference bank during the static
    flip on a match. It requires the completed sector read before either bank moves.
    The native charged current retains both ports of a supplied weak pulse in
    the trace, with the selected final channel labeled separately from the parent.
    The native offset requires a selected charged record and a supplied trigger.
    A bank setup booking prepares two companion banks from the certified
    occupied seeds. The two-port writer continues to take its FreshRecord seeds.
    Address zero can take its own tagged doublet readout as the position input.
    Record export moves the completed two-bit record into a single FIFO and
    retains both the outgoing record and the updated buffer in the trace.
    Reference renewal uses a supplied seed and open receiver state, with both
    boundary exits retained for the caller.
    """
    if label.generation not in range(3) or label.signed_axis not in range(8) or label.protocol not in _PHASE_INDEX:
        raise ValueError('Invalid encoded wire label.')
    schedule = validate_wire_schedule(
        bookings, address=address, horizon=horizon, quarter_ticks=quarter_ticks, short_flip=short_flip,
        charged_current=charged_current, other_ticks=other_ticks, reads_before_crossing=reads_before_crossing,
        admits=admits, compact_gapped=compact_gapped, class_restricted_static=class_restricted_static,
        class_restricted_reference=class_restricted_reference,
        serial_swap=serial_swap, fused_address_zero=fused_address_zero, share_fused_flip=share_fused_flip,
    )
    if address == 2 and target not in _PHASE_INDEX:
        raise ValueError('Unknown matched-test target.')
    if position_doublet is not None and address != 0:
        raise ValueError('Only address zero has a position visit to reuse the doublet readout.')
    controls = {} if controls is None else controls
    fused_bypass_loop = fused_address_zero and any(booking.event in _FUSED_RETURN for booking, _ in schedule)
    fused_export_loop = fused_address_zero and not any(booking.event in _FUSED_CROSSING for booking, _ in schedule)
    if fused_address_zero:
        if label.generation != 1 or label.active:
            raise ValueError('The fused route needs a generation-one static wire.')
        if controls or fresh_record is None or static_amplitudes is None or reference_amplitudes is None:
            raise ValueError('The fused route needs native controls, fresh record seeds, and both carrier banks.')
        carriers = GLUE_CLASS_CARRIERS[3]
        if not static_amplitudes.keys() <= carriers or not reference_amplitudes.keys() <= carriers:
            raise ValueError('The fused route needs conjugate-spinor carrier banks.')
        glue_index = 2
        channel_index = _PHASE_INDEX[label.protocol]
        channel = carrier_frame(glue_index, channel_index)
        frame = {carrier_frame(glue_index, index) for index in range(8)}
        if crossing_state is None:
            crossing_state = {carrier_frame(glue_index, label.signed_axis) + channel: 1}
        if any(point[:4] not in frame or point[4:] != channel for point in crossing_state):
            raise ValueError('The fused crossing state must use the scheduled static protocol channel.')
    if class_restricted_reference and 'reference_flip' not in controls and reference_amplitudes is None:
        raise ValueError('The class-restricted reference flip requires a supplied reference bank.')
    if (crossing_state is not None or parallel_swap) and not (compact_gapped or fused_address_zero):
        raise ValueError('Coherent crossing states and parallel swap pairs require compact gapped mode.')
    if parallel_swap and serial_swap:
        raise ValueError('Choose either parallel or serial fixed swap pulses.')
    if serial_swap:
        swap_state = serial_swap_state
    elif parallel_swap:
        swap_state = parallel_swap_state
    else:
        swap_state = compact_swap_state
    if compact_gapped:
        active_work = {'node_enter', 'node_leave', 'vacancy_probe', 'reference_renewal'}
        starts = {booking.event: booking.start for booking, _ in schedule}
        for booking, _ in schedule:
            if starts['gapped_crossing'] < booking.start < starts['gapped_return']:
                if booking.event not in active_work or booking.event in controls:
                    raise ValueError('Compact crossing requires native axis-independent work on the active wall.')
    intrinsic = {'doublet', 'match_first', 'match_second', 'gapped_crossing', 'gapped_return'}
    native = {'vacancy_probe', 'offset', 'bank_setup', 'record_export', 'glued_crossing'}
    if fused_address_zero:
        native.update(_FUSED_PULSES + _FUSED_RETURN)
    if reference_renewal is not None:
        native.add('reference_renewal')
    if charged_current and charged_current_pulse is not None and 'charged_current' not in controls:
        if charged_current_pulse.exit_axis not in range(4):
            raise ValueError('The charged-current exit axis must be 0 (lepton) or 1–3 (quark colors).')
        native.add('charged_current')
    if static_amplitudes is not None:
        native.add('static_flip')
    if reference_node is not None and address != 0:
        if _NODE_LEGS & controls.keys() and not _NODE_LEGS <= controls.keys():
            raise ValueError('Supply both custom node legs or use the reversible handoff for both.')
        native |= _NODE_LEGS
    if address == 0 and fresh_record is not None:
        native |= _NATIVE_WRITER
        for writer, consumer in (('position', 'sector'), ('sector', 'reference_flip')):
            if writer in controls and consumer not in controls:
                raise ValueError(f'A supplied {writer} control also requires a supplied {consumer} control.')
    for booking, _ in schedule:
        if booking.event not in intrinsic and booking.event not in native and booking.event not in controls:
            if booking.event == 'static_flip':
                raise ValueError('static_flip requires a supplied carrier bank or control operation.')
            if booking.event == 'reference_renewal':
                raise ValueError('reference_renewal requires a supplied seed and receiver state or control operation.')
            raise ValueError(f'{booking.event} requires a supplied control operation.')

    records = WireRecords()
    trace = []
    for booking, end in schedule:
        event = booking.event
        executed = True
        if event == 'doublet':
            records = records._replace(doublet=shared_doublet_read({address: label})[address])
        elif event in ('match_first', 'match_second'):
            phase = 1j ** (_PHASE_INDEX[label.protocol] - _PHASE_INDEX[target])
            readout = interference_readout({0: 1}, {0: phase if event == 'match_first' else phase**2})
            if event == 'match_first':
                records = records._replace(match_first=readout)
            else:
                retained = records.match_first.plus[0] * readout.plus[0]
                records = records._replace(
                    match_second=readout,
                    selected=(target != 'neutral' and not label.active and label.generation == 2 and retained == 1),
                )
        elif event == 'gapped_crossing':
            if crossing_state is not None:
                glue = _wall_class(label.generation, label.active) - 1
                channel = carrier_frame(glue, _PHASE_INDEX[label.protocol])
                if any(point[4:] != channel for point in crossing_state):
                    raise ValueError('The coherent crossing state must use the scheduled static protocol channel.')
                crossed = swap_state(crossing_state, glue_index=glue)
                records = records._replace(crossing_state=crossed)
            label = (_compact_gapped_crossing(label, reverse=False)
                     if compact_gapped else gapped_crossing(label))
        elif event == 'gapped_return':
            if records.crossing_state is not None:
                glue = _wall_class(label.generation, label.active) - 1
                restored = swap_state(records.crossing_state, glue_index=glue, reverse=True)
                records = records._replace(crossing_state=restored)
            label = (_compact_gapped_crossing(label, reverse=True)
                     if compact_gapped else undo_gapped_crossing(label))
        elif event == 'offset':
            if records.selected:
                if event in controls:
                    label = controls[event](label, records)
                elif offset_trigger is not None:
                    records = records._replace(offset=_apply_offset(offset_trigger))
        elif event in controls:
            label = controls[event](label, records)
        elif event in _FUSED_STATIC:
            index = _FUSED_STATIC.index(event)
            bank = static_amplitudes if index == 0 else records.static_amplitudes
            pulse = _FUSED_FLIP_WORD[index]
            if share_fused_flip and matched:
                reference = reference_amplitudes if index == 0 else records.reference_amplitudes
                tagged = {(tag, carrier): value for tag, block in enumerate((bank, reference))
                          for carrier, value in block.items()}
                result = apply_shared_flip_pulse(tagged, pulse, glue_classes={0: 3, 1: 3})
                records = records._replace(
                    static_amplitudes={carrier: value for (tag, carrier), value in result.items() if tag == 0},
                    reference_amplitudes={carrier: value for (tag, carrier), value in result.items() if tag == 1},
                )
            else:
                records = records._replace(static_amplitudes=apply_flip_pulse(bank, pulse, glue_class=3))
                if share_fused_flip:
                    records = records._replace(reference_amplitudes=dict(reference_amplitudes))
        elif event in _FUSED_CROSSING:
            index = _FUSED_CROSSING.index(event)
            if index == 0:
                fused_word = fused_address_zero_word(channel_index, matched=matched)
            executed = index < len(fused_word)
            if executed:
                root = fused_word[index]
                state = transport_reference_seed(records.crossing_state, lambda point: reflect_pair(point, root))
                records = records._replace(crossing_state=state)
            if fused_bypass_loop and index == len(fused_word) - 1:
                records = records._replace(reference_amplitudes=dict(reference_amplitudes))
                label = crossed._replace(active=False)
        elif event in _FUSED_REFERENCE:
            index = _FUSED_REFERENCE.index(event)
            bank = dict(reference_amplitudes) if index == 0 else records.reference_amplitudes
            executed = matched
            if executed:
                bank = apply_flip_pulse(bank, _FUSED_FLIP_WORD[index], glue_class=3)
            records = records._replace(reference_amplitudes=bank)
            if index == len(_FUSED_REFERENCE) - 1 and not fused_export_loop:
                # The export loop eliminates both wire maps and keeps the
                # original label. Only the open route publishes this endpoint.
                label = crossed._replace(active=matched)
        elif event in _FUSED_RETURN:
            index = _FUSED_RETURN.index(event)
            root = fused_word[-1 - index]
            state = transport_reference_seed(records.crossing_state, lambda point: reflect_pair(point, root))
            records = records._replace(crossing_state=state)
            if index == len(_FUSED_RETURN) - 1:
                label = undo_gapped_crossing(crossed)
        elif event == 'bank_setup':
            banks = PreparedRecordBanks(prepare_companion_bank(), prepare_companion_bank())
            records = records._replace(record_banks=banks)
        elif event == 'glued_crossing':
            label = glued_crossing(label)
        elif event == 'reference_renewal':
            records = records._replace(renewed_reference=renew_reference(reference_renewal))
        elif event == 'charged_current':
            result = shared_charged_current({address: label}, {address: records.doublet}, {address: charged_current_pulse})
            records = records._replace(charged_current=result[address])
        elif event == 'static_flip':
            glue_class = _wall_class(label.generation, False)
            amplitudes = static_flip(static_amplitudes, glue_class=glue_class, short_flip=short_flip,
                                     class_restricted=class_restricted_static)
            records = records._replace(static_amplitudes=amplitudes)
        elif event == 'node_enter':
            # ReferenceNode.restoring_two_classes. At a nonzero address one
            # endpoint is vector (the reference class) and the other is not.
            source_class = _wall_class(label.generation, label.active)
            endpoints = {_wall_class(address, False), _wall_class(address, True)}
            if source_class not in endpoints:
                raise ValueError('The wire carrier class must be an endpoint of the reference-node route.')
            destination_class, = endpoints - {source_class}
            carrier_map = dict(reference_node.carrier_map)
            if (carrier_map.keys() != GLUE_CLASS_CARRIERS[source_class]
                    or set(carrier_map.values()) != GLUE_CLASS_CARRIERS[destination_class]):
                raise ValueError('The node carrier map must pair the two complete classes at this address.')
            bank = handoff_carrier_class(reference_node.amplitudes, carrier_map)
            records = records._replace(node_bank=CarrierBank(destination_class, bank))
        elif event == 'node_leave':
            reverse = {target: source for source, target in carrier_map.items()}
            bank = handoff_carrier_class(records.node_bank.amplitudes, reverse)
            records = records._replace(node_bank=CarrierBank(source_class, bank))
        elif event == 'position':
            # The representative charge axes 0–3 give the same bits for every colour.
            axis = _PHASE_INDEX[label.protocol]
            if position_doublet is None:
                visit = write_position_record(axis, fresh_record.position_seed)
            else:
                static_read = position_doublet[1]
                visit = position_from_doublet(axis, fresh_record.position_seed,
                                              plus=static_read.plus[0], minus=static_read.minus[0])
                records = records._replace(doublet=position_doublet)
            records = records._replace(position_visit=visit)
        elif event == 'sector':
            visit, record = write_sector_record(records.position_visit, fresh_record.sector_seed,
                                               colour_reference=fresh_record.colour_reference)
            records = records._replace(sector_visit=visit, heavy_record=record)
            if fused_address_zero:
                crossed = gapped_crossing(label)
                wire = Wire(crossed.generation, crossed.active, channel_index, crossed.signed_axis)
                matched = controlled_insertion(wire, record, fresh_record.selected) != wire
                if fused_bypass_loop and matched:
                    raise ValueError('The fused bypass loop requires a nonmatching record.')
                records = records._replace(crossing_state=dict(crossing_state))
        elif event == 'reference_flip':
            wire = Wire(label.generation, label.active, _PHASE_INDEX[label.protocol], label.signed_axis)
            flipped = controlled_insertion(wire, records.heavy_record, fresh_record.selected)
            if class_restricted_reference:
                amplitudes = dict(reference_amplitudes)
                if flipped.active != label.active:
                    glue_class = _wall_class(label.generation, label.active)
                    amplitudes = static_flip(amplitudes, glue_class=glue_class, short_flip=short_flip,
                                             class_restricted=True)
                records = records._replace(reference_amplitudes=amplitudes)
            label = label._replace(active=flipped.active)
        elif event == 'record_export':
            if records.heavy_record is None:
                raise ValueError('record_export requires a completed two-bit record from the writer.')
            payload: Record | FusedRouteRecord = records.heavy_record
            if fused_export_loop:
                payload = FusedRouteRecord(payload, 'matched' if matched else 'bypass')
            outgoing, buffer = record_transport_tick(payload, export_buffer)
            records = records._replace(heavy_record=None, record_export=RecordExport(outgoing, buffer))
        elif event == 'vacancy_probe':
            phase_index = wire_hypercharge_thirds(label.protocol, label.active)
            readout = interference_readout({0: 1}, {0: _VACANCY_PHASES[phase_index % 8]})
            records = records._replace(vacancy_probe=readout)
        trace.append(WireStep(booking, end, label, records, executed))
    return tuple(trace)
