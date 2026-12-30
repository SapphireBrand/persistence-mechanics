"""Shared epsilon colour singlet and median junction for nucleon wire routes."""

from collections.abc import Mapping
from math import sqrt
from typing import NamedTuple

from pmk_down_quark_route import down_quark_route
from pmk_up_quark_route import up_quark_route
from pmk_wire_schedule import WireLabel


Triple = tuple[int, int, int]
Wires = tuple[WireLabel, WireLabel, WireLabel]
Mode = tuple[int, int]  # colour and signed carrier index
JointMode = tuple[Mode, Mode, Mode]
_EPSILON = {(0, 1, 2): 1, (0, 2, 1): -1, (1, 0, 2): -1,
            (1, 2, 0): 1, (2, 0, 1): 1, (2, 1, 0): -1}
_ROUTES = {'up': up_quark_route, 'down': down_quark_route}


class SingletJunction(NamedTuple):
    site: Triple
    leg_lengths: Triple

    @property
    def total_length(self) -> int:
        return sum(self.leg_lengths)


def singlet_junction(positions: tuple[Triple, Triple, Triple]) -> SingletJunction:
    """Join all three legs at their coordinatewise median on the cubic lattice."""
    site = tuple(sorted(axis)[1] for axis in zip(*positions, strict=True))
    lengths = tuple(sum(abs(value - junction) for value, junction in zip(point, site, strict=True))
                    for point in positions)
    return SingletJunction(site, lengths)


def prepare_baryon_amplitudes(carrier_amplitudes: Mapping[Triple, complex]) -> dict[JointMode, complex]:
    """Tensor supplied joint carrier amplitudes with the normalized epsilon tensor."""
    return {tuple(zip(colours, carriers, strict=True)): sign * amplitude / sqrt(6)
            for carriers, amplitude in carrier_amplitudes.items() for colours, sign in _EPSILON.items()}


def baryon_wall_route(
    wires: Wires, amplitudes: Mapping[JointMode, complex], *, colour_exchange: tuple[int, int],
) -> tuple[Wires, dict[JointMode, complex]]:
    """Apply the three wire permutations to the joint colour singlet."""
    carrier_modes = set()
    for mode in amplitudes:
        colours, carriers = zip(*mode, strict=True)
        if colours not in _EPSILON:
            raise ValueError('Each baryon colour term must use all three colours.')
        carrier_modes.add(carriers)
    for carriers in carrier_modes:
        coefficient = amplitudes.get(tuple(enumerate(carriers)), 0)
        for colours, sign in _EPSILON.items():
            if amplitudes.get(tuple(zip(colours, carriers, strict=True)), 0) != sign * coefficient:
                raise ValueError('The colour amplitudes must form an antisymmetric singlet.')

    crossed_wires, leg_maps = [], []
    for leg, wire in enumerate(wires):
        route = _ROUTES[wire.protocol]
        crossed_wires.append(route(wire, {}, colour_exchange=colour_exchange).wire)
        # Compute the basis permutation on this leg before moving the joint
        # amplitudes, which keeps their correlations intact.
        leg_maps.append({mode: next(iter(route(wire, {mode: 1}, colour_exchange=colour_exchange).amplitudes))
                         for mode in {joint[leg] for joint in amplitudes}})

    carried = {tuple(mapping[mode] for mapping, mode in zip(leg_maps, joint, strict=True)): amplitude
               for joint, amplitude in amplitudes.items()}
    return tuple(crossed_wires), carried
