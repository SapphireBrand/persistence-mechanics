"""Exact 64-state spin–flavour projection from Lean's AxialCount."""

from collections.abc import Sequence
from fractions import Fraction
from itertools import permutations
from typing import NamedTuple


Vector = tuple[Fraction, ...]
_PLACES = (1, 4, 16)  # flavour u=0/d=1; spin up=0/down=1 in each digit.


def _change_flavour(state: Vector, source: int, *, axial: bool = False) -> Vector:
    result = [Fraction(0)] * 64
    for index, amplitude in enumerate(state):
        if amplitude == 0:
            continue
        for place in _PLACES:
            digit = index // place % 4
            if digit % 2 == source:
                destination = index + (1 - 2 * source) * place
                weight = -1 if axial and digit >= 2 else 1
                result[destination] += weight * amplitude
    return tuple(result)


def raise_isospin(state: Vector, *, axial: bool = False) -> Vector:
    """Sum tau-plus or sigma-z tau-plus over all three carrier positions."""
    return _change_flavour(state, 1, axial=axial)


def inner(left: Vector, right: Vector) -> Fraction:
    return sum((a * b for a, b in zip(left, right, strict=True)), Fraction(0))


def _proton_seed() -> Vector:
    result = [Fraction(0)] * 64
    for digits, amplitude in (((0, 0, 3), 2), ((0, 2, 1), -1), ((2, 0, 1), -1)):
        for order in permutations(range(3)):
            index = sum(place * digits[leg] for place, leg in zip(_PLACES, order, strict=True))
            result[index] += amplitude
    return tuple(result)


PROTON = _proton_seed()
NEUTRON = _change_flavour(PROTON, 0)
_PROTON_NORM = inner(PROTON, PROTON)
_NEUTRON_NORM = inner(NEUTRON, NEUTRON)


class SpinFlavourProjection(NamedTuple):
    vector: Fraction
    axial: Fraction
    residual: Vector


def project_neutron(state: Sequence[int | Fraction]) -> SpinFlavourProjection:
    """Project both currents onto the proton and retain the orthogonal input."""
    if len(state) != 64:
        raise ValueError('Expected 64 spin–flavour amplitudes.')
    amplitudes = tuple(Fraction(amplitude) for amplitude in state)
    if any(amplitude and sum(index // place % 2 for place in _PLACES) != 2
           for index, amplitude in enumerate(amplitudes)):
        raise ValueError('The spin–flavour input must have one up and two down flavours.')
    vector = inner(PROTON, raise_isospin(amplitudes)) / _PROTON_NORM
    axial = inner(PROTON, raise_isospin(amplitudes, axial=True)) / _PROTON_NORM
    overlap = inner(NEUTRON, amplitudes) / _NEUTRON_NORM
    residual = tuple(a - overlap * n for a, n in zip(amplitudes, NEUTRON, strict=True))
    return SpinFlavourProjection(vector, axial, residual)


def undo_spin_flavour_projection(projection: SpinFlavourProjection) -> Vector:
    """Recover the input using T-minus p = n and the equal nucleon norms."""
    restored = tuple(r + projection.vector * n for r, n in zip(projection.residual, NEUTRON, strict=True))
    if project_neutron(restored) != projection:
        raise ValueError('The retained spin–flavour amplitudes and matrix elements disagree.')
    return restored
