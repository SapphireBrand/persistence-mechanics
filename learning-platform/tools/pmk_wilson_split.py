"""The original and vacuum-preserving cubic Wilson splits from Paper II.

The paper writes matrices in product order. On an input state, the axis
rotations execute in order 2, 1, 0. Equation 22 applies the combined
on-site exponential. Equation 25 applies three inverse on-site beta
rotations and then the wall hop.
"""

from typing import NamedTuple

import numpy as np

from pmk_bound_clock import BETA, OnsiteUpdate, RootRotation, periodic_spinor_field


CUBIC_AXES = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


class InverseBetaRotation(NamedTuple):
    tau: float

    def apply_periodic(self, field: np.ndarray) -> np.ndarray:
        """Apply R_beta(tau)† independently at each site."""
        return np.cos(self.tau) * field - 1j * np.sin(self.tau) * (field @ BETA.T)


def wilson_split_program(tau: float) -> tuple[RootRotation | InverseBetaRotation | OnsiteUpdate, ...]:
    """Return the corrected Eq. 25 factors in execution order."""
    correction = (InverseBetaRotation(tau),) * 3
    return (*_axis_rotations(tau), *correction, OnsiteUpdate(tau, m0=0))


def original_wilson_split_program(tau: float) -> tuple[RootRotation | OnsiteUpdate, ...]:
    """Return the original Eq. 22 factors in execution order."""
    # H_0 = W + 3 beta_8. The shared coin exponentiates W - m0 beta_8.
    return (*_axis_rotations(tau), OnsiteUpdate(tau, m0=-len(CUBIC_AXES)))


def _axis_rotations(tau: float) -> tuple[RootRotation, ...]:
    return tuple(RootRotation(None, axis, tau) for axis in reversed(CUBIC_AXES))


def _apply_program(
    field: np.ndarray, operations: tuple[RootRotation | InverseBetaRotation | OnsiteUpdate, ...],
) -> np.ndarray:
    state = periodic_spinor_field(field)
    for operation in operations:
        state = operation.apply_periodic(state)
    return state


def apply_wilson_split_periodic(field: np.ndarray, tau: float) -> np.ndarray:
    """Apply the corrected split to a periodic (nx, ny, nz, 8) field."""
    return _apply_program(field, wilson_split_program(tau))


def apply_original_wilson_split_periodic(field: np.ndarray, tau: float) -> np.ndarray:
    """Apply the original Eq. 22 split to a periodic (nx, ny, nz, 8) field."""
    return _apply_program(field, original_wilson_split_program(tau))
