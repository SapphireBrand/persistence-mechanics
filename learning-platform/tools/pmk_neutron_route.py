"""Paper V neutron colour route for three light u, d, d wire constituents.

The route retains the full epsilon singlet and uses the same cubic-lattice
junction as the proton. It updates the wire labels on fixed endpoints.
"""

from collections.abc import Mapping
from typing import NamedTuple

from pmk_baryon_route import (
    JointMode, SingletJunction, Triple, Wires, baryon_wall_route, prepare_baryon_amplitudes, singlet_junction,
)


class NeutronState(NamedTuple):
    wires: Wires
    positions: tuple[Triple, Triple, Triple]
    amplitudes: Mapping[JointMode, complex]

    @property
    def junction(self) -> SingletJunction:
        return singlet_junction(self.positions)

    @property
    def charge(self) -> int:
        return 0

    @property
    def baryon_number(self) -> int:
        return 1


def prepare_neutron_singlet(
    wires: Wires, positions: tuple[Triple, Triple, Triple], carrier_amplitudes: Mapping[Triple, complex],
) -> NeutronState:
    """Attach the shared colour singlet to the supplied neutron carriers."""
    return NeutronState(wires, positions, prepare_baryon_amplitudes(carrier_amplitudes))


def neutron_route(state: NeutronState, *, colour_exchange: tuple[int, int]) -> NeutronState:
    """Cross all three wires, retaining the joint state for exact reversal."""
    if sorted(wire.protocol for wire in state.wires) != ['down', 'down', 'up']:
        raise ValueError('A neutron route requires one up wire and two down wires.')
    if any(wire.generation != 1 for wire in state.wires):
        raise ValueError('The light up and down wires require placed generation 1.')
    wires, carried = baryon_wall_route(state.wires, state.amplitudes, colour_exchange=colour_exchange)
    return NeutronState(wires, state.positions, carried)
