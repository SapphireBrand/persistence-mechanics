"""Compare two intermediate-site contributions of the full aligned walk.

Both amplitudes go from (0,0,0) to (2,1,1) in two walk ticks. Route A
passes through (1,1,0) and route B through (1,0,1) at the first tick.
"""

from __future__ import annotations

import argparse
from math import pi, sqrt

import numpy as np

from pmk_bound_clock import walk_tick_3d


R = (1, 1, 0)
S = (1, 0, 1)


def route_operators(tau: float, m0: float, samples: int = 26) -> tuple[np.ndarray, np.ndarray]:
    """Return the two conditional path operators on the eight internal modes."""
    # Each pass has at most 12 factors that can shift any one coordinate
    # by a unit. The two-pass support is at most [-24, 24] on each axis.
    # A grid of 26 or more isolates Fourier coefficients at 0 and +/-1.
    if samples < 26:
        raise ValueError("Use at least 26 momentum samples per axis to avoid aliasing.")

    angles = 2 * pi * np.arange(samples) / samples
    yz = np.stack(np.meshgrid(angles, angles, indexing="ij"), axis=-1).reshape(-1, 2)
    kernel = np.zeros((2, 8, 8), dtype=complex)
    for angle in angles:
        k = np.column_stack((np.full(len(yz), angle), yz))
        weights = np.exp(1j * (k @ np.array((R, S)).T))
        kernel += np.einsum("pd,pij->dij", weights, walk_tick_3d(k, tau, m0))
    through_r, through_s = kernel / samples**3
    # Applying K(r) first puts the packet at r. K(s) then takes it to r+s.
    return through_s @ through_r, through_r @ through_s


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tau", type=float, default=0.1, help="walk step size")
    parser.add_argument("--samples", type=int, default=26, help="momentum samples per axis")
    args = parser.parse_args()
    if not 0 < args.tau <= 1 or args.samples < 26:
        parser.error("Use tau in (0, 1] and at least 26 momentum samples per axis.")

    m0 = 1 + sqrt(2) - 0.2
    route_a, route_b = route_operators(args.tau, m0, args.samples)
    common = np.minimum(abs(route_a), abs(route_b))
    phase_difference = np.angle(route_a * route_b.conj())
    print(f"Two full ticks: tau={args.tau:g}, m0={m0:.6f}, {args.samples} samples per axis")
    print("Mode indices are zero-based in the two-wall chiral basis.")
    print("Output  Input        Route A amplitude        Route B amplitude   Phase A-B (rad)")
    for output, source in zip(*np.where(common > 1e-12), strict=True):
        a, b = route_a[output, source], route_b[output, source]
        print(f"{output:>6} {source:>6} {a:>24.8g} {b:>24.8g}"
              f" {phase_difference[output, source]:>17.8g}")


if __name__ == "__main__":
    main()
