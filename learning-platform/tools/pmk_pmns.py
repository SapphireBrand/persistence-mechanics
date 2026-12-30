"""Standalone three-neutrino mixing from Paper IV, Section VI, Eqs. 17–23.

The three rotations reuse the CKM composition convention. Columns label
mass modes (1, 2, 3) and rows label flavor modes (electron, muon, tau).
The CP lag is the reflex golden angle 2*pi/phi specified in Eq. (22).
"""

from math import isfinite, pi, sqrt

import numpy as np
from numpy.typing import ArrayLike

from pmk_flavor_crossing import (
    PAPER_VACUUM_IMPEDANCE, FlavorRotation, three_flavor_matrix, three_flavor_program,
)


GOLDEN_RATIO = (1 + sqrt(5)) / 2
NEUTRINO_CP_PHASE = 2 * pi / GOLDEN_RATIO


def pmns_program(vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE) -> tuple[FlavorRotation, ...]:
    """Evaluate the Paper IV mixing angles and return the three factors."""
    if not isfinite(vacuum_impedance) or vacuum_impedance < 3:
        raise ValueError('The vacuum impedance must be finite and at least three.')
    s12 = sqrt(1 / (2 * GOLDEN_RATIO))
    s23 = sqrt((1 + pi / 21) / 2)
    s13 = sqrt(3 / vacuum_impedance)
    return three_flavor_program(s12, s13, s23, NEUTRINO_CP_PHASE)


def pmns_matrix(vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE) -> np.ndarray:
    """Return the unitary PMNS matrix in the mass-to-flavor convention."""
    return three_flavor_matrix(pmns_program(vacuum_impedance))


def _apply(matrix: np.ndarray, amplitudes: ArrayLike) -> np.ndarray:
    state = np.asarray(amplitudes, dtype=complex)
    if state.shape != (3,) or not np.all(np.isfinite(state)):
        raise ValueError('Supply three finite complex amplitudes.')
    return matrix @ state


def mass_to_flavor(amplitudes: ArrayLike, *, vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE) -> np.ndarray:
    """Transform a column of mass amplitudes into flavor amplitudes."""
    return _apply(pmns_matrix(vacuum_impedance), amplitudes)


def flavor_to_mass(amplitudes: ArrayLike, *, vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE) -> np.ndarray:
    """Invert the transformation using the adjoint PMNS matrix."""
    return _apply(pmns_matrix(vacuum_impedance).conj().T, amplitudes)
