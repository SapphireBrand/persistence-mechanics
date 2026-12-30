"""Paper V's pion conjugate loops as standalone wire prototypes.

Each supplied same-flavour component carries a quark and its conjugate on
opposite walls. Their real colour and wall permutations act on both legs.
The opposite quarter-turn phases cancel on the joint packet. Lean's two-line
binding theorem leaves physical admission and binding dynamics as inputs.
"""

from collections.abc import Mapping
from typing import NamedTuple

from pmk_meson_loop import JointMode, QUARK_ROUTES, conjugate_wall_loop, prepare_colour_pair
from pmk_wire_schedule import WireLabel


class PionComponent(NamedTuple):
    quark: WireLabel
    antiquark: WireLabel
    amplitudes: Mapping[JointMode, complex]


class PionState(NamedTuple):
    components: tuple[PionComponent, ...]

    @property
    def charge(self) -> int:
        return 0


def prepare_pion_component(
    quark: WireLabel, antiquark: WireLabel, carrier_amplitudes: Mapping[tuple[int, int], complex],
) -> PionComponent:
    """Tensor the supplied carrier amplitudes with sum_c |c, anti-c> / sqrt(3)."""
    return PionComponent(quark, antiquark, prepare_colour_pair(carrier_amplitudes))


def pion_route(
    state: PionState, *, colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> PionState:
    """Carry each coherent flavour component around the two-wall loop."""
    components = []
    for quark, antiquark, amplitudes in state.components:
        if (quark.protocol not in QUARK_ROUTES or antiquark.protocol != quark.protocol
                or antiquark.generation != quark.generation or antiquark.active == quark.active):
            raise ValueError('A neutral pion requires same-flavour, same-generation legs on opposite walls.')
        components.append(PionComponent(*conjugate_wall_loop(
            quark, antiquark, amplitudes, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
        )))
    return PionState(tuple(components))


def charged_pion_route(
    component: PionComponent, *, colour_exchange: tuple[int, int], phase_quarters: int = 0, charge: int = 1,
) -> PionComponent:
    """Carry the charged colour singlet through the shared pion loop."""
    quark, antiquark, amplitudes = component
    if charge not in (-1, 1):
        raise ValueError('A charged pion must have charge +1 or -1.')
    flavours = ('up', 'down') if charge == 1 else ('down', 'up')
    if ((quark.protocol, antiquark.protocol) != flavours
            or quark.generation != antiquark.generation or quark.active == antiquark.active):
        legs = 'up and antidown' if charge == 1 else 'down and antiup'
        raise ValueError(f'This charged pion requires same-generation {legs} legs on opposite walls.')
    return PionComponent(*conjugate_wall_loop(
        quark, antiquark, amplitudes, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    ))
