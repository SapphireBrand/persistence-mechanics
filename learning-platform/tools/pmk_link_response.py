"""Paper II's common scalar/gauge link response and Eq. (42) expansion.

The link compares a destination field with the transported source field.
The squared minus-port amplitude is a workload weight for general fields.
Eq. (42) applies when both branches start from the same field and one is
transported by the exponential of a supplied Hermitian generator.
"""

from math import isfinite
from typing import NamedTuple

import numpy as np
from numpy.typing import ArrayLike

from pmk_interference_readout import price_comparison_weight, squared_amplitude_norm


class LinkResponse(NamedTuple):
    exact_penalty: float
    response_cost: float

    @property
    def comparison_weight(self) -> float:
        return self.exact_penalty / 4


class LinkExpansion(NamedTuple):
    transported: np.ndarray
    exact: LinkResponse
    quadratic_penalty: float
    absolute_error: float
    error_bound: float | None


def _field_vector(field: ArrayLike) -> np.ndarray:
    vector = np.atleast_1d(np.asarray(field, dtype=complex))
    if vector.ndim != 1 or not vector.size or not np.all(np.isfinite(vector)):
        raise ValueError('The field must be a nonempty finite scalar or vector.')
    return vector


def link_response(
    reference: ArrayLike, transported: ArrayLike, *, primitive_cost: float,
    events_per_repair: int = 1,
) -> LinkResponse:
    """Evaluate c0 × m × ||reference − transported||²/4 in a common frame."""
    reference = _field_vector(reference)
    transported = _field_vector(transported)
    if reference.shape != transported.shape:
        raise ValueError('The reference and transported fields must have the same shape.')
    return _price_penalty(reference - transported, primitive_cost, events_per_repair)


def _price_penalty(difference: np.ndarray, primitive_cost: float, events_per_repair: int) -> LinkResponse:
    penalty = squared_amplitude_norm(difference)
    _, charge = price_comparison_weight(
        penalty / 4, primitive_cost=primitive_cost, events_per_repair=events_per_repair,
    )
    return LinkResponse(penalty, charge)


def finite_angle_link_response(
    field: ArrayLike, generator: ArrayLike, epsilon: float, *, primitive_cost: float,
    events_per_repair: int = 1,
) -> LinkExpansion:
    """Compare φ with exp(i ε Θ)φ and return the penalty and Eq. (42) diagnostics.

    The bound is supplied only if every eigenphase |ε λ_k| is at most one.
    Penalties and the bound are squared norms before multiplication by c0 m/4.
    """
    vector = _field_vector(field)
    matrix = np.atleast_2d(np.asarray(generator, dtype=complex))
    if (matrix.shape != (vector.size, vector.size) or not np.all(np.isfinite(matrix))
            or not np.allclose(matrix, matrix.conj().T, atol=0, rtol=1e-12)):
        raise ValueError('The generator must be a finite Hermitian operator matching the field.')
    if not isfinite(epsilon):
        raise ValueError('The angle scale must be finite.')

    eigenvalues, basis = np.linalg.eigh(matrix / 2 + matrix.conj().T / 2)
    angles = epsilon * eigenvalues
    if not np.all(np.isfinite(angles)):
        raise ValueError('The scaled eigenphases must be finite.')
    coordinates = basis.conj().T @ vector
    delta = -np.expm1(1j * angles)
    difference = delta * coordinates
    exact = _price_penalty(difference, primitive_cost, events_per_repair)
    transported = vector - basis @ difference

    angle_sq = angles**2
    weights = np.abs(coordinates)**2
    quadratic = float(weights @ angle_sq)
    # x² - |1 - exp(ix)|² loses precision at tiny x. Evaluate its Taylor
    # series there, with the first omitted term below double precision.
    error_terms = angle_sq - np.abs(delta)**2
    small = np.abs(angles) <= 1 / 16
    x2 = angle_sq[small]
    error_terms[small] = x2**2 * (1 / 12 + x2 * (-1 / 360 + x2 * (1 / 20160 - x2 / 1814400)))
    absolute_error = abs(float(weights @ error_terms))
    bound = (5 / 48) * float(weights @ (angle_sq**2)) if np.all(np.abs(angles) <= 1) else None
    return LinkExpansion(transported, exact, quadratic, absolute_error, bound)
