"""Paper V's down-quark route and tier-zero geometric accounting.

The wire update uses the negative colour channels of Lean's ProtocolInventory
and the same colour and wall permutations as the up route. Paper V's static
anchor adds sigma to D in the tier-zero load. The load is separate from the
wire permutation and its timing.
"""

from collections.abc import Mapping
from fractions import Fraction
from typing import Generic, NamedTuple

from pmk_colour_routing import colour_wall_route
from pmk_wire_schedule import Amplitude, WireLabel


class DownQuarkState(NamedTuple, Generic[Amplitude]):
    wire: WireLabel
    amplitudes: dict[tuple[int, int], Amplitude]

    @property
    def charge(self) -> Fraction:
        return Fraction(-1, 3)

    @property
    def manifold_dimension(self) -> int:
        return 4

    @property
    def colour_bulk(self) -> bool:
        return True

    @property
    def tier_zero_symmetry_load(self) -> int:
        """The additive static anchor, sigma, from Paper V and E8Values."""
        return 5

    @property
    def tier_zero_geometric_load(self) -> int:
        return self.manifold_dimension + self.tier_zero_symmetry_load


def down_quark_route(
    wire: WireLabel, amplitudes: Mapping[tuple[int, int], Amplitude], *, colour_exchange: tuple[int, int],
) -> DownQuarkState[Amplitude]:
    """Route a down packet and reverse it by repeating the supplied swap."""
    if wire.protocol != 'down':
        raise ValueError('The down-quark route requires a down wire.')
    return DownQuarkState(*colour_wall_route(wire, amplitudes, colour_exchange=colour_exchange))
