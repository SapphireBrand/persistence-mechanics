"""TwoSiteHandoff.lean on the closed edge from sender 1 to receiver 0.

The stream hop operates on both ends of the edge. A supplied exchange
decision adds the local carrier reflection at the receiver after arrival.
"""

from collections.abc import Hashable, Mapping
from typing import TypeVar

from pmk_actual_root_repair import Carrier, actual_root_repair
from pmk_walk_reference_protocol import Amplitudes, shift_stream, stream_hop


TWO_SITE_ROUTE = {0: 1, 1: 0}
Mode = TypeVar('Mode', bound=Hashable)


def handoff_carrier_class(
    amplitudes: Amplitudes, carrier_map: Mapping[Carrier, Carrier],
) -> dict[Carrier, complex]:
    """Move a carrier bank along a bijection between disjoint carrier classes."""
    return _handoff_slots(amplitudes, carrier_map)


def shared_carrier_handoff(
    amplitudes: Mapping[tuple[int, Carrier], complex], carrier_maps: Mapping[int, Mapping[Carrier, Carrier]],
    *, reverse: bool = False,
) -> dict[tuple[int, Carrier], complex]:
    """Apply disjoint address-tagged handoff routes as one reversible slot permutation."""
    route = {(address, source): (address, target) for address, mapping in carrier_maps.items()
             for source, target in mapping.items()}
    return _handoff_slots(amplitudes, route, reverse=reverse)


def _handoff_slots(
    amplitudes: Mapping[Mode, complex], carrier_map: Mapping[Mode, Mode], *, reverse: bool = False,
) -> dict[Mode, complex]:
    inverse = {target: source for source, target in carrier_map.items()}
    if len(inverse) != len(carrier_map) or carrier_map.keys() & inverse.keys():
        raise ValueError('A class handoff requires a bijection between disjoint carrier sets.')
    mapping = inverse if reverse else carrier_map
    if not amplitudes.keys() <= mapping.keys():
        raise ValueError('The handoff bank contains a carrier outside the source class.')

    # Pair each occupied source slot with its empty destination slot. The
    # inverse permutation returns both the payload and the empty slots.
    route = {source: mapping[source] for source in amplitudes}
    slots = {**dict.fromkeys(route.values(), 0j), **amplitudes}
    shifted = shift_stream(slots, route | {target: source for source, target in route.items()})
    return {target: shifted[target] for target in route.values()}


def two_site_handoff(
    state: Mapping[int, Amplitudes], *, exchange: bool,
) -> dict[int, dict[Carrier, complex]]:
    """Return the bypass or exchange state. Missing amplitudes are zero."""
    arrived = stream_hop(state, TWO_SITE_ROUTE)
    if exchange:
        arrived[0] = actual_root_repair(arrived[0])
    return arrived


def undo_two_site_handoff(
    state: Mapping[int, Amplitudes], *, exchange: bool,
) -> dict[int, dict[Carrier, complex]]:
    """Undo the receiver reflection first, then reverse the two-site hop."""
    before_exchange = dict(state)
    if exchange:
        before_exchange[0] = actual_root_repair(state[0])
    return stream_hop(before_exchange, TWO_SITE_ROUTE)
