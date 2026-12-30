"""Paper V's up-quark route using Lean's colour and wall permutations.

The bulk leg applies a supplied colour transposition to the channel label,
leaving the signed amplitude carrier alone. The glued crossing exchanges
walls and preserves the channel's colour and sign. These two permutations
commute, so repeating the route with the same exchange reverses it.
"""

from collections.abc import Mapping
from fractions import Fraction
from typing import Generic, NamedTuple

from pmk_colour_routing import colour_wall_route
from pmk_wire_schedule import Amplitude, WireLabel


class UpQuarkState(NamedTuple, Generic[Amplitude]):
    wire: WireLabel
    amplitudes: dict[tuple[int, int], Amplitude]

    @property
    def charge(self) -> Fraction:
        return Fraction(2, 3)

    @property
    def manifold_dimension(self) -> int:
        return 4

    @property
    def colour_bulk(self) -> bool:
        return True


def up_quark_route(
    wire: WireLabel, amplitudes: Mapping[tuple[int, int], Amplitude], *, colour_exchange: tuple[int, int],
) -> UpQuarkState[Amplitude]:
    """Route a packet with amplitudes keyed by (colour, signed carrier index)."""
    if wire.protocol != 'up':
        raise ValueError('The up-quark route requires an up wire.')
    return UpQuarkState(*colour_wall_route(wire, amplitudes, colour_exchange=colour_exchange))
