"""An on-site realization of Paper II's candidate scalar bridge (Eq. 32).

The left wall's positive-chirality vacuum modes pair with the right wall's
negative-chirality vacuum modes. The scalar adds a coupling on those modes
with its adjoint in the reverse block. The background wall hop acts on the
complementary modes. The supplied Yukawa coupling and occupancy are a
choice of representation and scale for this prototype.
"""

from cmath import exp
from dataclasses import dataclass
from math import isfinite, sqrt

import numpy as np
from numpy.typing import ArrayLike

from pmk_bound_clock import BETA_SPIN, HOP
from pmk_link_response import LinkExpansion, finite_angle_link_response


# HOP = -beta P_+ on the source wall. Adding beta gives the complementary
# map beta P_-, which sends the right vacuum modes to the left vacuum modes.
VACUUM_BRIDGE = BETA_SPIN + HOP


@dataclass(frozen=True)
class ScalarWallLink:
    occupancy: float
    yukawa: float
    scalar_phase: float = 0.0

    def __post_init__(self) -> None:
        if not isfinite(self.occupancy) or self.occupancy < 0:
            raise ValueError('Scalar occupancy must be finite and nonnegative.')
        if not isfinite(self.yukawa) or not isfinite(self.scalar_phase):
            raise ValueError('The Yukawa coupling and scalar phase must be finite.')

    @property
    def induced_mass(self) -> float:
        """Positive rest energy in the former vacuum sector, in wall-hop units."""
        return abs(self.yukawa) * sqrt(self.occupancy)

    def hamiltonian(self, *, background_phase: float = 0.0) -> np.ndarray:
        """Zero-momentum generator including the background wall hop."""
        if not isfinite(background_phase):
            raise ValueError('The background link phase must be finite.')
        scalar = sqrt(self.occupancy) * exp(1j * self.scalar_phase)
        hop = exp(1j * background_phase) * HOP + self.yukawa * scalar * VACUUM_BRIDGE
        zero = np.zeros_like(hop)
        return np.block([[zero, hop], [hop.conj().T, zero]])

    def response(
        self, field: ArrayLike, tau: float, *, primitive_cost: float,
        events_per_repair: int = 1, background_phase: float = 0.0,
    ) -> LinkExpansion:
        """Evolve by exp(-i tau H) and price the comparison with the supplied field."""
        return finite_angle_link_response(
            field, self.hamiltonian(background_phase=background_phase), -tau,
            primitive_cost=primitive_cost, events_per_repair=events_per_repair,
        )
