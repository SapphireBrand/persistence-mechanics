"""Reversible two-flavor rotation with protected carriers and a mismatch FIFO."""

from collections.abc import Hashable, Mapping, Set
from cmath import exp
from math import sqrt
from typing import NamedTuple, TypeVar

import numpy as np

from pmk_actual_root_repair import VECTOR_CARRIERS, Carrier
from pmk_interface_crossing import InterfaceCrossing, interface_crossing, undo_interface_crossing
from pmk_walk_reference_protocol import Amplitudes, WALK_CARRIERS


SOURCE, RECEIVER = 1, 0
Mode = TypeVar('Mode', bound=Hashable)
# Paper III's vacuum impedance, used in the Paper IV admittances.
PAPER_VACUUM_IMPEDANCE = 137.035999212


class FlavorRotation(NamedTuple):
    first: int
    second: int
    amplitude: complex


def three_flavor_program(s12: float, s13: float, s23: float, phase: float) -> tuple[FlavorRotation, ...]:
    """Return the R23 U13 R12 factors in the order applied to a column."""
    return (
        FlavorRotation(0, 1, -s12),
        FlavorRotation(0, 2, -s13 * exp(1j * phase)),
        FlavorRotation(1, 2, -s23),
    )


def three_flavor_matrix(program: tuple[FlavorRotation, ...]) -> np.ndarray:
    """Compose the supplied two-port rotations in execution order."""
    matrix = np.eye(3, dtype=complex)
    for first, second, amplitude in program:
        rows = [first, second]
        matrix[rows] = np.asarray(flavor_rotation_matrix(amplitude)) @ matrix[rows]
    return matrix


def _split_carriers(
    amplitudes: Mapping[int, Amplitudes], identity_carriers: Set[Carrier],
) -> tuple[dict[int, dict[Carrier, complex]], dict[int, dict[Carrier, complex]]]:
    if len(identity_carriers) != 2 or not identity_carriers <= VECTOR_CARRIERS:
        raise ValueError('Supply two distinct protected vector carrier labels.')
    if amplitudes.keys() != {SOURCE, RECEIVER}:
        raise ValueError('Supply exactly the two flavor endpoints.')
    if any(not block.keys() <= VECTOR_CARRIERS for block in amplitudes.values()):
        raise ValueError('The endpoint carrier labels must be in the vector class.')

    active = WALK_CARRIERS - identity_carriers
    moving = {site: {k: a for k, a in block.items() if k in active} for site, block in amplitudes.items()}
    stationary = {site: {k: a for k, a in block.items() if k not in active} for site, block in amplitudes.items()}
    return moving, stationary


def flavor_rotation_matrix(amplitude: complex) -> tuple[tuple[complex, complex], tuple[complex, complex]]:
    """Return the two-port rotation with the given source-to-receiver amplitude."""
    magnitude = abs(amplitude)
    if not magnitude <= 1:
        raise ValueError('The flavor mixing amplitude must have magnitude at most one.')
    cosine = sqrt(1 - magnitude**2)
    return (cosine, -amplitude.conjugate()), (amplitude, cosine)


def rotate_flavor_amplitudes(
    source: Mapping[Mode, complex], receiver: Mapping[Mode, complex], amplitude: complex,
) -> tuple[dict[Mode, complex], dict[Mode, complex]]:
    """Apply the two-port rotation separately to each carrier label."""
    (aa, ab), (ba, bb) = flavor_rotation_matrix(amplitude)
    output_source, output_receiver = {}, {}
    for carrier in source.keys() | receiver.keys():
        a, b = source.get(carrier, 0), receiver.get(carrier, 0)
        output_source[carrier] = aa * a + ab * b
        output_receiver[carrier] = ba * a + bb * b
    return output_source, output_receiver


def flavor_crossing(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, scale: int, identity_carriers: Set[Carrier], mixing_amplitude: complex,
) -> InterfaceCrossing:
    """Apply the flavor rotation and return both ports and the outgoing record."""
    moving, stationary = _split_carriers(amplitudes, identity_carriers)
    crossing = interface_crossing(moving, fine_word, records, scale=scale, exchange=False)
    source, receiver = rotate_flavor_amplitudes(
        crossing.amplitudes[RECEIVER], crossing.amplitudes[SOURCE], mixing_amplitude,
    )
    return crossing._replace(amplitudes={
        SOURCE: stationary[SOURCE] | source,
        RECEIVER: stationary[RECEIVER] | receiver,
    })


def undo_flavor_crossing(
    crossing: InterfaceCrossing, *, scale: int, identity_carriers: Set[Carrier], mixing_amplitude: complex,
) -> tuple[dict[int, dict[Carrier, complex]], int, tuple[int, ...]]:
    """Reverse the rotation and then undo the handoff and FIFO update."""
    moving, stationary = _split_carriers(crossing.amplitudes, identity_carriers)
    source, receiver = rotate_flavor_amplitudes(moving[SOURCE], moving[RECEIVER], -mixing_amplitude)
    arrivals = crossing._replace(amplitudes={RECEIVER: source, SOURCE: receiver})
    restored, word, records = undo_interface_crossing(arrivals, scale=scale, exchange=False)
    return {site: stationary[site] | block for site, block in restored.items()}, word, records
