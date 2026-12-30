"""Shared colour-singlet wire operations for the pion and kaon prototypes."""

from collections.abc import Mapping
from math import sqrt

from pmk_down_quark_route import down_quark_route
from pmk_up_quark_route import up_quark_route
from pmk_wire_schedule import WireLabel


Mode = tuple[int, int]  # colour and signed carrier index
JointMode = tuple[Mode, Mode]
QUARK_ROUTES = {'up': up_quark_route, 'down': down_quark_route}
COLOUR_PAIR_NORM = sqrt(3)


def prepare_colour_pair(
    carrier_amplitudes: Mapping[tuple[int, int], complex], *, normalized: bool = True,
) -> dict[JointMode, complex]:
    """Tensor with the matched colour sum, optionally keeping sqrt(3) factored out."""
    if normalized:
        carrier_amplitudes = {mode: amplitude / COLOUR_PAIR_NORM for mode, amplitude in carrier_amplitudes.items()}
    return {((colour, left), (colour, right)): amplitude
            for (left, right), amplitude in carrier_amplitudes.items() for colour in range(3)}


def conjugate_wall_loop(
    quark: WireLabel, antiquark: WireLabel, amplitudes: Mapping[JointMode, complex],
    *, colour_exchange: tuple[int, int], phase_quarters: int,
) -> tuple[WireLabel, WireLabel, dict[JointMode, complex]]:
    """Apply the real wire permutations and opposite phases to a joint singlet."""
    carriers = set()
    for (colour, left), (anticolour, right) in amplitudes:
        if colour != anticolour or colour not in range(3):
            raise ValueError('Each colour must pair with its matching anticolour.')
        carriers.add((left, right))
    for left, right in carriers:
        coefficient = amplitudes.get(((0, left), (0, right)), 0)
        if any(amplitudes.get(((colour, left), (colour, right)), 0) != coefficient for colour in range(1, 3)):
            raise ValueError('The three colour terms must form a coherent singlet.')

    return _conjugate_wall_permutation(
        quark, antiquark, amplitudes, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )


def cross_colour_pair_component(
    quark: WireLabel, antiquark: WireLabel, amplitudes: Mapping[tuple[int, int], complex], *, colour: int,
) -> tuple[WireLabel, WireLabel, dict[tuple[int, int], complex]]:
    """Cross one matched colour–anticolour component with its colour held fixed."""
    if colour not in range(3):
        raise ValueError('Expected a colour index 0–2.')
    joint = {((colour, left), (colour, right)): amplitude for (left, right), amplitude in amplitudes.items()}
    quark, antiquark, crossed = _conjugate_wall_permutation(
        quark, antiquark, joint, colour_exchange=(colour, colour), phase_quarters=0,
    )
    return quark, antiquark, {(left, right): amplitude for ((_, left), (_, right)), amplitude in crossed.items()}


def _conjugate_wall_permutation(
    quark: WireLabel, antiquark: WireLabel, amplitudes: Mapping[JointMode, complex],
    *, colour_exchange: tuple[int, int], phase_quarters: int,
) -> tuple[WireLabel, WireLabel, dict[JointMode, complex]]:
    wires, leg_maps = [], []
    for leg, wire in enumerate((quark, antiquark)):
        route = QUARK_ROUTES[wire.protocol]
        wires.append(route(wire, {}, colour_exchange=colour_exchange).wire)
        # Conjugating the real basis permutation leaves its map unchanged.
        leg_maps.append({mode: next(iter(route(wire, {mode: 1}, colour_exchange=colour_exchange).amplitudes))
                         for mode in {joint[leg] for joint in amplitudes}})

    phase = (1, 1j, -1, -1j)[phase_quarters % 4]
    conjugate_phase = phase.conjugate()
    carried = {(leg_maps[0][left], leg_maps[1][right]): phase * amplitude * conjugate_phase
               for (left, right), amplitude in amplitudes.items()}
    return wires[0], wires[1], carried
