"""Paper V proton prototype with Lean's epsilon singlet and median junction.

The three constituent wire operations share one supplied colour exchange.
Positions are retained across this internal update. The junction determines
the shortest total flux length on the supplied cubic lattice, while physical
transport along those legs and its timing are separate inputs.
"""

from collections.abc import Mapping
from typing import NamedTuple

from pmk_baryon_route import (
    JointMode, SingletJunction, Triple, Wires, baryon_wall_route, prepare_baryon_amplitudes, singlet_junction,
)


class ProtonState(NamedTuple):
    wires: Wires
    positions: tuple[Triple, Triple, Triple]
    amplitudes: Mapping[JointMode, complex]

    @property
    def junction(self) -> SingletJunction:
        return singlet_junction(self.positions)

    @property
    def charge(self) -> int:
        return 1


def prepare_proton_singlet(
    wires: Wires, positions: tuple[Triple, Triple, Triple],
    carrier_amplitudes: Mapping[Triple, complex],
) -> ProtonState:
    """Tensor supplied joint carrier amplitudes with the normalized epsilon tensor."""
    return ProtonState(wires, positions, prepare_baryon_amplitudes(carrier_amplitudes))


def proton_route(state: ProtonState, *, colour_exchange: tuple[int, int]) -> ProtonState:
    """Apply the three wire routes jointly, retaining the full signed singlet."""
    if sorted(wire.protocol for wire in state.wires) != ['down', 'up', 'up']:
        raise ValueError('A proton route requires two up wires and one down wire.')

    wires, carried = baryon_wall_route(state.wires, state.amplitudes, colour_exchange=colour_exchange)
    return ProtonState(wires, state.positions, carried)
