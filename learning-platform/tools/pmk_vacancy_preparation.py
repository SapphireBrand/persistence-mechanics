"""Lean's four-stage occupied-channel preparation with all plus ports kept.

Amplitudes are represented exactly in the fifth-root basis 1, z, z², z³.
Real and imaginary coefficients are rational, including the exact values of
finite Python complex inputs. The final minus port has only constant terms.
"""

from collections.abc import Callable, Mapping
from fractions import Fraction
from itertools import product
from typing import Generic, NamedTuple

from pmk_interference_readout import interference_ports
from pmk_cycle import PERIOD, Service
from pmk_neutrino_bypass import NeutralWirePacket
from pmk_protocol_dispatch import (
    CHANNEL_INVENTORY, STERILE_VACANCY, ChannelCode, ProtocolSite, Site, WirePacket, dispatch_protocols,
)
from pmk_wire_schedule import WireLabel, wire_hypercharge_thirds


# Lean writes the product in matrix order, so stage 4 acts first.
_STAGES = (4, 3, 2, 1)
# Same quiescent phases as the shared three-address wire experiments.
PROTOCOL_IDLE_TICKS = frozenset({1, 3, 5, 7, 9, 18, 27, 29, 31, 33, 42})
Coefficient = tuple[ChannelCode, int, int]  # channel, real/imaginary part, fifth-root exponent
ExactPort = dict[Coefficient, Fraction]
ExactAmplitude = tuple[Fraction, Fraction]  # exact real and imaginary parts after filtering


class VacancyPreparation(NamedTuple):
    minus: ExactPort
    plus_ports: tuple[ExactPort, ...]

    @property
    def occupied(self) -> dict[ChannelCode, complex]:
        """Return the filtered bank in the usual complex representation."""
        return _constant_amplitudes(self.minus)


class PreparedProtocolDispatch(NamedTuple, Generic[Site]):
    state: dict[Site, ProtocolSite[ExactAmplitude]]
    plus_ports: dict[Site, dict[int, tuple[ExactPort, ...]]]
    sterile_wires: dict[Site, WireLabel]


class ProtocolTick(NamedTuple):
    tick: int
    service: Service | None
    operation: str
    channel: ChannelCode | None = None
    stage: int | None = None


def protocol_cycle_schedule() -> tuple[ProtocolTick, ...]:
    """Book capture, four comparisons, 12 colour-label reads, and 15 dispatches."""
    operations = iter((('capture', None, None),
                       *(('compare', None, stage) for stage in _STAGES),
                       *(('colour_read', code, None) for code, ch in CHANNEL_INVENTORY.items() if ch.colour is not None),
                       *(('dispatch', code, None) for code in CHANNEL_INVENTORY if code != STERILE_VACANCY)))
    # The service addresses label active slots; the operation-to-address
    # binding is supplied by this prototype.
    labels = iter(Service(*values) for values in product(range(2), range(2), range(8)))
    return tuple(ProtocolTick(tick, None, 'idle') if tick in PROTOCOL_IDLE_TICKS
                 else ProtocolTick(tick, next(labels), *next(operations)) for tick in range(PERIOD))


def _constant_amplitudes(port: ExactPort) -> dict[ChannelCode, complex]:
    if any(value for (_, _, exponent), value in port.items() if exponent != 0):
        raise ValueError('Expected the fifth-root terms to cancel.')
    return {code: complex(value, port[code, 1, 0]) for (code, part, exponent), value in port.items()
            if part == 0 and exponent == 0}


def _phase_transport(port: ExactPort, stage: int) -> ExactPort:
    shifted = dict.fromkeys(port, Fraction(0))
    for (code, part, exponent), value in port.items():
        protocol = CHANNEL_INVENTORY[code].protocol
        charge = wire_hypercharge_thirds('neutral' if protocol in (None, 'neutrino') else protocol, code.active)
        target = (exponent + stage * charge) % 5
        if target == 4:
            # z⁴ = −1 − z − z² − z³ for a primitive fifth root.
            for degree in range(4):
                shifted[code, part, degree] -= value
        else:
            shifted[code, part, target] += value
    return shifted


def _encode_bank(amplitudes: Mapping[ChannelCode, complex]) -> ExactPort:
    if not amplitudes.keys() <= CHANNEL_INVENTORY.keys():
        raise ValueError('Expected labels from the 16-channel inventory.')
    return {(code, part, exponent): Fraction(value) if exponent == 0 else Fraction(0)
            for code, amplitude in amplitudes.items() for part, value in enumerate((amplitude.real, amplitude.imag))
            for exponent in range(4)}


def _compare_stage(current: ExactPort, stage: int) -> tuple[ExactPort, ExactPort]:
    return interference_ports(current, _phase_transport(current, stage))


def prepare_occupied_channels(amplitudes: Mapping[ChannelCode, complex]) -> VacancyPreparation:
    """Apply the four coherent comparisons and retain all orthogonal exits."""
    current = _encode_bank(amplitudes)
    plus_ports = []
    for stage in _STAGES:
        plus, current = _compare_stage(current, stage)
        plus_ports.append(plus)
    return VacancyPreparation(current, tuple(plus_ports))


def undo_vacancy_preparation(result: VacancyPreparation) -> dict[ChannelCode, complex]:
    """Recover the input from the final minus port and the four plus ports."""
    current = result.minus
    for stage, plus in zip(reversed(_STAGES), reversed(result.plus_ports), strict=True):
        if plus.keys() != current.keys():
            raise ValueError('The plus and minus ports must use the same coefficients.')
        restored = {key: plus[key] + value for key, value in current.items()}
        rotated = {key: plus[key] - value for key, value in current.items()}
        if _phase_transport(restored, stage) != rotated:
            raise ValueError('The retained ports do not match a fresh-input comparison.')
        current = restored
    return _constant_amplitudes(current)


def _capture_banks(state: Mapping[Site, ProtocolSite[complex]]) -> tuple[dict[Site, dict[int, ExactPort]], dict[Site, WireLabel]]:
    captured = {}
    sterile_wires = {}
    for site, cell in state.items():
        if not cell.packets.keys() <= CHANNEL_INVENTORY.keys():
            raise ValueError('Expected labels from the 16-channel inventory.')
        if STERILE_VACANCY in cell.packets:
            raise ValueError('Supply the reserved channel in the sterile register.')
        banks: dict[int, dict[ChannelCode, complex]] = {}
        for code, packet in cell.packets.items():
            for index, value in packet.amplitudes.items():
                banks.setdefault(index, {})[code] = value
        if cell.sterile is not None:
            wire = cell.sterile.wire
            if (wire.active or wire.protocol != 'neutral' or wire.generation not in range(3)
                    or wire.signed_axis not in range(8) or any(index not in range(8) for index in cell.sterile.amplitudes)):
                raise ValueError('The sterile register requires a static neutral wire and valid carrier indices.')
            sterile_wires[site] = wire
            for index, value in cell.sterile.amplitudes.items():
                banks.setdefault(index, {})[STERILE_VACANCY] = value

        captured[site] = {index: _encode_bank(bank) for index, bank in banks.items()}
    return captured, sterile_wires


def _filtered_sites(
    state: Mapping[Site, ProtocolSite[complex]], banks: Mapping[Site, Mapping[int, ExactPort]],
) -> dict[Site, ProtocolSite[ExactAmplitude]]:
    prepared_sites = {}
    for site, cell in state.items():
        payloads = {code: {} for code in cell.packets}
        for index, port in banks[site].items():
            for code, part, exponent in port:
                if code != STERILE_VACANCY and part == 0 and exponent == 0:
                    payloads[code][index] = (port[code, 0, 0], port[code, 1, 0])
        prepared_sites[site] = ProtocolSite({code: WirePacket(packet.wire, payloads[code])
                                             for code, packet in cell.packets.items()})
    return prepared_sites


def prepare_and_dispatch_protocols(
    state: Mapping[Site, ProtocolSite[complex]], forward: Mapping[Site, Site], *, colour_exchange: tuple[int, int],
) -> PreparedProtocolDispatch[Site]:
    """Prepare each signed carrier bank and dispatch its exact occupied amplitudes."""
    banks, sterile_wires = _capture_banks(state)
    plus_ports = {site: {index: () for index in local} for site, local in banks.items()}
    for stage in _STAGES:
        for site, local in banks.items():
            for index, port in local.items():
                plus, local[index] = _compare_stage(port, stage)
                plus_ports[site][index] += (plus,)
    prepared_sites = _filtered_sites(state, banks)
    dispatched = dispatch_protocols(prepared_sites, forward, colour_exchange=colour_exchange)
    return PreparedProtocolDispatch(dispatched, plus_ports, sterile_wires)


def toggle_colour_read(
    staged: frozenset[Site], labels: Mapping[Site, frozenset[ChannelCode]], code: ChannelCode,
) -> frozenset[Site]:
    """Copy the label's presence into staging by reversible XOR."""
    return staged ^ frozenset(site for site, channels in labels.items() if code in channels)


def run_prepared_protocol_cycle(
    state: Mapping[Site, ProtocolSite[complex]], forward: Mapping[Site, Site], *, colour_exchange: tuple[int, int],
    on_service: Callable[[ProtocolTick], None] | None = None,
) -> tuple[PreparedProtocolDispatch[Site], tuple[ProtocolTick, ...]]:
    """Execute the booked operations, leaving arrivals staged for the next refresh."""
    schedule = protocol_cycle_schedule()
    arrivals: dict[Site, dict[ChannelCode, WirePacket[ExactAmplitude]]] = {site: {} for site in state}
    colour_reads: dict[ChannelCode, frozenset[Site]] = {}
    for slot in schedule:
        if slot.operation == 'capture':
            banks, sterile_wires = _capture_banks(state)
            labels = {site: frozenset(cell.packets) for site, cell in state.items()}
            plus_ports = {site: {index: () for index in local} for site, local in banks.items()}
        elif slot.operation == 'compare':
            for site, local in banks.items():
                for index, port in local.items():
                    plus, local[index] = _compare_stage(port, slot.stage)
                    plus_ports[site][index] += (plus,)
            if slot.stage == _STAGES[-1]:
                prepared = _filtered_sites(state, banks)
        elif slot.operation == 'colour_read':
            # The channel code is the label factor. Keep only the source sites
            # for that label, leaving all carrier amplitudes in `prepared`.
            colour_reads[slot.channel] = toggle_colour_read(frozenset(), labels, slot.channel)
        elif slot.operation == 'dispatch':
            code = slot.channel
            sources = (colour_reads.pop(code) if CHANNEL_INVENTORY[code].colour is not None
                       else {site for site, channels in labels.items() if code in channels})
            source = {site: ProtocolSite({code: cell.packets[code]} if site in sources else {})
                      for site, cell in prepared.items()}
            shard = dispatch_protocols(source, forward, colour_exchange=colour_exchange)
            for site, cell in shard.items():
                if arrivals[site].keys() & cell.packets.keys():
                    raise ValueError('Two services targeted the same channel in one refresh.')
                arrivals[site].update(cell.packets)
        if slot.service is not None and on_service is not None:
            on_service(slot)

    dispatched = {site: ProtocolSite(packets) for site, packets in arrivals.items()}
    return PreparedProtocolDispatch(dispatched, plus_ports, sterile_wires), schedule


def undo_prepared_protocol_dispatch(
    result: PreparedProtocolDispatch[Site], forward: Mapping[Site, Site], *, colour_exchange: tuple[int, int],
) -> dict[Site, ProtocolSite[complex]]:
    """Reverse the routes and recover the original sterile and payload amplitudes."""
    prepared_sites = dispatch_protocols(result.state, forward, colour_exchange=colour_exchange, reverse=True)
    restored_sites = {}
    for site, cell in prepared_sites.items():
        payloads = {code: {} for code in cell.packets}
        sterile = {}
        for index, ports in result.plus_ports[site].items():
            minus = {
                (code, part, exponent): Fraction(0) if exponent or code == STERILE_VACANCY
                else cell.packets[code].amplitudes[index][part]
                for code, part, exponent in ports[0]
            }
            for code, value in undo_vacancy_preparation(VacancyPreparation(minus, ports)).items():
                if code == STERILE_VACANCY:
                    sterile[index] = value
                else:
                    payloads[code][index] = value
        wire = result.sterile_wires.get(site)
        restored_sites[site] = ProtocolSite(
            {code: WirePacket(packet.wire, payloads[code]) for code, packet in cell.packets.items()},
            NeutralWirePacket(wire, sterile) if wire is not None else None,
        )
    return restored_sites
