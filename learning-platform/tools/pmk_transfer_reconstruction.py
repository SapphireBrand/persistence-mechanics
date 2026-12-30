"""Paper II's finite detailed-balance reconstruction (Appendix A).

Rows of T index source states and columns index destination states. The
positive weights and nonnegative transfer entries can be supplied without
normalization. Detailed balance makes S = diag(sqrt(pi)) T diag(1/sqrt(pi))
symmetric. Its nonzero eigenvalues, including negative ones, give real
energies through the two-tick transfer S². Phase evolution acts in the
orthonormal state coordinates of that symmetrized operator.
"""

from math import isfinite
from typing import NamedTuple

import numpy as np
from numpy.typing import ArrayLike


class TransferReconstruction(NamedTuple):
    symmetric_transfer: np.ndarray
    transfer_eigenvalues: np.ndarray
    eigenvectors: np.ndarray
    energies: np.ndarray

    def evolve(self, amplitudes: ArrayLike, time: float) -> np.ndarray:
        """Apply exp(-i H t) in the symmetrized state basis."""
        state = np.asarray(amplitudes, dtype=complex)
        if state.shape != self.energies.shape or not np.all(np.isfinite(state)):
            raise ValueError('Supply one finite amplitude per state.')
        if not isfinite(time):
            raise ValueError('Evolution time must be finite.')
        with np.errstate(over='ignore'):
            angles = time * self.energies
        if not np.all(np.isfinite(angles)):
            raise ValueError('Evolution phases must be finite.')
        coordinates = self.eigenvectors.T @ state
        return self.eigenvectors @ (np.exp(-1j * angles) * coordinates)


def reconstruct_transfer(transfer: ArrayLike, weights: ArrayLike) -> TransferReconstruction:
    """Validate detailed balance and recover the two-tick spectral energies."""
    matrix, weights = np.asarray(transfer), np.asarray(weights)
    if np.iscomplexobj(matrix) or np.iscomplexobj(weights):
        raise ValueError('Transfer entries and weights must be real.')
    matrix, weights = matrix.astype(float), weights.astype(float)
    if (matrix.ndim != 2 or not matrix.size or matrix.shape[0] != matrix.shape[1]
            or not np.all(np.isfinite(matrix)) or np.any(matrix < 0)):
        raise ValueError('The transfer must be a nonempty square matrix with finite nonnegative entries.')
    if weights.shape != (matrix.shape[0],) or not np.all(np.isfinite(weights)) or np.any(weights <= 0):
        raise ValueError('Supply one finite positive weight per state.')

    roots = np.sqrt(weights)
    with np.errstate(over='ignore', invalid='ignore'):
        symmetric = (roots[:, None] * matrix) / roots[None, :]
    if not np.all(np.isfinite(symmetric)):
        raise ValueError('The rescaled transfer must be finite.')
    # For positive weights, symmetry of S is equivalent to detailed balance.
    if not np.allclose(symmetric, symmetric.T, rtol=1e-12, atol=0):
        raise ValueError('The transfer and weights do not satisfy detailed balance.')
    symmetric = symmetric / 2 + symmetric.T / 2
    eigenvalues, eigenvectors = np.linalg.eigh(symmetric)
    magnitudes = np.abs(eigenvalues)
    scale = magnitudes.max()
    tolerance = matrix.shape[0] * np.finfo(float).eps
    if scale == 0 or np.any(magnitudes / scale <= tolerance):
        raise ValueError('The symmetric transfer must be injective at working precision.')

    # -log(lambda²) = -2 log(|lambda|), avoiding a numerical square before the logarithm.
    energies = -2 * np.log(magnitudes)
    return TransferReconstruction(symmetric, eigenvalues, eigenvectors, energies)
