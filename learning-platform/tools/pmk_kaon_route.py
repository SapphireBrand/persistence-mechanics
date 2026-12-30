"""Paper V neutral-kaon wire prototype for a light down and antistrange pair.

Lean's MassHop places the down-type point and line carriers at indices 1
and 0, respectively. The loop keeps those placements and reuses the pion's
colour singlet and conjugate phases. The inter-generation leak is a ledger
term from HadronRest, separate from the reversible wire permutation.
"""

from collections.abc import Mapping
from math import pi
from typing import NamedTuple

from pmk_meson_loop import JointMode, conjugate_wall_loop, prepare_colour_pair
from pmk_wire_schedule import WireLabel


class KaonState(NamedTuple):
    down: WireLabel
    antistrange: WireLabel
    amplitudes: Mapping[JointMode, complex]

    @property
    def charge(self) -> int:
        return 0

    @property
    def occupied_cells(self) -> int:
        """The colour-singlet base chi plus one line carrier's sigma cells."""
        return 7

    @property
    def generation_leak_ledger(self) -> float:
        """The dimensionless neutral-kaon term −2π/(ν−χ)."""
        return -2 * pi / (16 - 2)


def prepare_kaon(
    down: WireLabel, antistrange: WireLabel, carrier_amplitudes: Mapping[tuple[int, int], complex],
) -> KaonState:
    """Attach the matched colour–anticolour singlet to the supplied carriers."""
    return KaonState(down, antistrange, prepare_colour_pair(carrier_amplitudes))


def kaon_route(state: KaonState, *, colour_exchange: tuple[int, int], phase_quarters: int = 0) -> KaonState:
    """Carry a neutral kaon across both walls and retain both generation keys."""
    down, antistrange, amplitudes = state
    if (down.protocol, down.generation, antistrange.protocol, antistrange.generation) != ('down', 1, 'down', 0):
        raise ValueError('K0 requires a light down wire at placement 1 and an antistrange wire at placement 0.')
    if down.active == antistrange.active:
        raise ValueError('The two kaon legs must occupy opposite walls.')
    return KaonState(*conjugate_wall_loop(
        down, antistrange, amplitudes, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    ))
