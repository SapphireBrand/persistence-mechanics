"""Paper V's colourless, unanchored neutrino route on a supplied site stream.

WireSchedule uses the neutral label for both the occupied active neutrino and
its static sterile register partner. The light bypass streams only the active
packets. Static data, if supplied in the gapped register, stays at its site.
"""

from collections.abc import Hashable, Mapping
from typing import Generic, NamedTuple, TypeVar

from pmk_walk_reference_protocol import shift_stream
from pmk_wire_schedule import Amplitude, WireLabel


Site = TypeVar('Site', bound=Hashable)


class NeutralWirePacket(NamedTuple, Generic[Amplitude]):
    wire: WireLabel
    amplitudes: Mapping[int, Amplitude]


class NeutralSite(NamedTuple, Generic[Amplitude]):
    active: NeutralWirePacket[Amplitude] | None = None
    sterile: NeutralWirePacket[Amplitude] | None = None


def neutrino_bypass(
    state: Mapping[Site, NeutralSite[Amplitude]], forward: Mapping[Site, Site], *, reverse: bool = False,
) -> dict[Site, NeutralSite[Amplitude]]:
    """Transport the active neutral stream and leave the sterile register in place."""
    if forward.keys() != state.keys() or set(forward.values()) != state.keys():
        raise ValueError('The route must be a permutation of the sites.')
    for site in state.values():
        for packet, active_wall in ((site.active, True), (site.sterile, False)):
            if packet is None:
                continue
            wire = packet.wire
            if wire.protocol != 'neutral' or wire.active != active_wall:
                raise ValueError('Expected the neutral channel on the designated active or sterile wall.')
            if wire.generation not in range(3) or wire.signed_axis not in range(8):
                raise ValueError('Expected a placed generation 0–2 and signed carrier index 0–7.')
            if any(index not in range(8) for index in packet.amplitudes):
                raise ValueError('Expected amplitude carrier indices 0–7.')

    route = {target: source for source, target in forward.items()} if reverse else forward
    arrivals = shift_stream({site: cell.active for site, cell in state.items()}, route)
    return {site: NeutralSite(arrivals[site], cell.sterile) for site, cell in state.items()}
