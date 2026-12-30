"""Standalone K+ prototype with a reversible two-port weak interface.

The light up and antistrange wires keep their placements through the shared
kaon wall loop. The active up leg drives a supplied-model weak rotation with
Paper V's amplitude 1/sqrt(2). The orthogonal port remains in the state. Lean
supplies the chiral projector and a separate ledger term, while admission of
this two-port wire update remains a model input.
"""

from collections.abc import Mapping
from math import pi, sqrt
from typing import NamedTuple

from pmk_flavor_crossing import rotate_flavor_amplitudes
from pmk_meson_loop import JointMode, conjugate_wall_loop, prepare_colour_pair
from pmk_wire_schedule import WireLabel


WEAK_AMPLITUDE = 1 / sqrt(2)


class ChargedKaonState(NamedTuple):
    up: WireLabel
    antistrange: WireLabel
    amplitudes: Mapping[JointMode, complex]
    retained: Mapping[JointMode, complex]

    @property
    def charge(self) -> int:
        return 1

    @property
    def occupied_cells(self) -> int:
        return 7

    @property
    def boundary_ledger(self) -> float:
        return 4 * pi

    @property
    def octet_ledger(self) -> float:
        return -1 / sqrt(2)


def prepare_charged_kaon(
    up: WireLabel, antistrange: WireLabel, carrier_amplitudes: Mapping[tuple[int, int], complex],
) -> ChargedKaonState:
    """Prepare the colour pair with an empty retained port."""
    return ChargedKaonState(up, antistrange, prepare_colour_pair(carrier_amplitudes), {})


def _weak_leg(state: ChargedKaonState, amplitude: float) -> ChargedKaonState:
    if not state.up.active:
        return state
    through, retained = rotate_flavor_amplitudes(state.amplitudes, state.retained, amplitude)
    return state._replace(amplitudes=through, retained=retained)


def charged_kaon_route(
    state: ChargedKaonState, *, colour_exchange: tuple[int, int], phase_quarters: int = 0, reverse: bool = False,
) -> ChargedKaonState:
    """Run the weak leg before crossing, or undo it after the inverse crossing."""
    if (state.up.protocol, state.up.generation, state.antistrange.protocol, state.antistrange.generation) != (
        'up', 1, 'down', 0,
    ):
        raise ValueError('K+ requires a light up wire at placement 1 and an antistrange wire at placement 0.')
    if state.up.active == state.antistrange.active:
        raise ValueError('The two kaon legs must occupy opposite walls.')

    if not reverse:
        state = _weak_leg(state, WEAK_AMPLITUDE)
    up, antistrange, through = conjugate_wall_loop(
        state.up, state.antistrange, state.amplitudes, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    _, _, retained = conjugate_wall_loop(
        state.up, state.antistrange, state.retained, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    crossed = ChargedKaonState(up, antistrange, through, retained)
    return _weak_leg(crossed, -WEAK_AMPLITUDE) if reverse else crossed
