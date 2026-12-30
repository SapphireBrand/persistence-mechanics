"""Scalar occupancy governor using Paper II's potential (Section VI.A–B).

For V(s) = a s + b s² on s = |phi|² >= 0, a negative a lets occupied
states cost less than the empty state, and positive b confines the
potential. Completing the square gives the unique radial minimum.
The wall-link adapter uses that occupancy as a supplied scalar background.
The trial local dynamics use a caller-supplied relaxation fraction.
"""

from dataclasses import dataclass, replace
from math import isfinite

from pmk_scalar_wall_link import ScalarWallLink


@dataclass(frozen=True)
class ScalarOccupancyGovernor:
    a: float
    b: float

    def __post_init__(self) -> None:
        if not isfinite(self.a) or not isfinite(self.b):
            raise ValueError('Potential coefficients must be finite.')
        if self.a >= 0 or self.b <= 0:
            raise ValueError('A stable nonzero occupancy requires a < 0 and b > 0.')
        if not isfinite(self.stable_occupancy) or self.stable_occupancy <= 0:
            raise ValueError('The stable occupancy must be representable as a positive finite number.')

    def potential(self, occupancy: float) -> float:
        """Evaluate the radial potential, with the empty state at zero cost."""
        if not isfinite(occupancy) or occupancy < 0:
            raise ValueError('Scalar occupancy must be finite and nonnegative.')
        return occupancy * (self.a + self.b * occupancy)

    @property
    def stable_occupancy(self) -> float:
        """The minimum -a/(2b), or μ²/(2λ) in Paper II's notation."""
        return (-self.a / 2) / self.b

    @property
    def minimum_potential(self) -> float:
        """The potential at the minimum, -a²/(4b)."""
        return (self.a / 2) * self.stable_occupancy

    def wall_link(self, *, yukawa: float, scalar_phase: float = 0.0) -> ScalarWallLink:
        """Supply the stable occupancy to the two-wall link."""
        return ScalarWallLink(occupancy=self.stable_occupancy, yukawa=yukawa, scalar_phase=scalar_phase)

    def relax_wall_link(self, link: ScalarWallLink, *, fraction: float) -> ScalarWallLink:
        """Take one local gradient step with step size fraction/(2b).

        The occupancy error contracts by 1 - fraction and the excess
        potential by its square. For 0 < fraction <= 1 the new occupancy
        stays between the old value and the equilibrium, even from zero.
        """
        if not 0 < fraction <= 1:
            raise ValueError('The relaxation fraction must be in (0, 1].')
        target = self.stable_occupancy
        if link.occupancy == target:
            return link
        occupancy = (1 - fraction) * link.occupancy + fraction * target
        return replace(link, occupancy=occupancy)
