"""Count root-phase pairs across successive two-hop reunions of the full walk.

At each reunion keep the two routes through R and S from pmk_route_phase.
Use Fourier coefficients to group identical integer phase pairs separately
in each internal mode. The on-site coin stays at its chosen numerical value.
"""

from __future__ import annotations

import argparse
from math import pi, sqrt

import numpy as np

from pmk_bound_clock import walk_tick_with_angles
from pmk_route_phase import R, S, route_operators


ONE_TICK_RADIUS = 12  # Half the maximum exponent, since m and n are even.
ONE_TICK_GRID = 2 * ONE_TICK_RADIUS + 1


def link_coefficients(samples: int, tau: float, m0: float) -> np.ndarray:
    """Extract the phase coefficients of the one-tick kernels at R and S."""
    spatial = 2 * pi * np.arange(samples) / samples
    momentum = np.stack(np.meshgrid(spatial, spatial, spatial, indexing="ij"), axis=-1).reshape(-1, 3)
    weights = np.exp(1j * (momentum @ np.array((R, S)).T))
    phases = pi * np.arange(ONE_TICK_GRID) / ONE_TICK_GRID
    angles = np.stack(np.meshgrid(phases, phases, indexing="ij"), axis=-1).reshape(-1, 2)
    kernels = np.zeros((len(angles), 2, 8, 8), dtype=complex)
    for start in range(0, len(angles), 8):
        axial, silent = angles[start:start + 8].T
        for left in range(0, len(momentum), 2400):
            section = slice(left, left + 2400)
            tick = walk_tick_with_angles(
                momentum[section], axial[:, None, None, None], silent[:, None, None, None], tau, m0
            )
            kernels[start:start + len(axial)] += np.einsum("pd,bpij->bdij", weights[section], tick)

    grid = kernels.reshape(ONE_TICK_GRID, ONE_TICK_GRID, 2, 8, 8) / samples**3
    coefficients = np.fft.fftshift(np.fft.fft2(grid, axes=(0, 1)), axes=(0, 1))
    return coefficients / ONE_TICK_GRID**2


def walking_diamond(coefficients: np.ndarray, reunions: int) -> np.ndarray:
    """Evaluate the summed two-route operator on an alias-free phase grid."""
    radius = 2 * ONE_TICK_RADIUS * reunions
    size = 2 * radius + 1
    grid = np.zeros((size, size, 2, 8, 8), dtype=complex)
    center = slice(radius - ONE_TICK_RADIUS, radius + ONE_TICK_RADIUS + 1)
    grid[center, center] = coefficients
    evaluations = np.fft.ifft2(np.fft.ifftshift(grid, axes=(0, 1)), axes=(0, 1)) * size**2
    through_r, through_s = np.moveaxis(evaluations, 2, 0)
    return through_s @ through_r + through_r @ through_s


def count_reunions(coefficients: np.ndarray, reunions: int) -> None:
    diamond = walking_diamond(coefficients, reunions)
    state = np.zeros((*diamond.shape[:2], 8, 1), dtype=complex)
    state[:, :, 0, 0] = 1
    size = diamond.shape[0]
    print("Reunions  Walk ticks    Distinct pairs at relative cutoffs      Most in one mode")
    print("                           1e-8       1e-10       1e-12                 1e-10")
    for count in range(1, reunions + 1):
        state = diamond @ state
        amplitudes = np.abs(np.fft.fft2(state[..., 0], axes=(0, 1))) / size**2
        scale = amplitudes.max()
        totals = [np.count_nonzero(np.any(amplitudes > scale * cutoff, axis=-1))
                  for cutoff in (1e-8, 1e-10, 1e-12)]
        maximum = np.count_nonzero(amplitudes > scale * 1e-10, axis=(0, 1)).max()
        print(f"{count:>8} {2 * count:>11} {totals[0]:>12} {totals[1]:>11}"
              f" {totals[2]:>11} {maximum:>21}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reunions", type=int, default=5)
    parser.add_argument("--samples", type=int, default=26, help="spatial momentum samples per axis")
    parser.add_argument("--tau", type=float, default=0.1)
    args = parser.parse_args()
    if args.reunions < 1 or args.samples < 4 or not 0 < args.tau <= 1:
        parser.error("Use positive reunions, at least four spatial samples, and tau in (0, 1].")

    m0 = 1 + sqrt(2) - 0.2
    coefficients = link_coefficients(args.samples, args.tau, m0)
    print(f"Input mode 0; tau={args.tau:g}; {args.samples} spatial samples per axis.")
    if args.samples >= 26:
        # Evaluate the phase polynomial at the original fixed rates and
        # compare with the direct two-tick calculation.
        powers = 2 * np.arange(-ONE_TICK_RADIUS, ONE_TICK_RADIUS + 1)
        axial = np.exp(-1j * args.tau * powers / 24)
        silent = np.exp(-1j * sqrt(2) * args.tau * powers / 24)
        r, s = np.einsum("i,j,ijdab->dab", axial, silent, coefficients)
        np.testing.assert_allclose((s @ r, r @ s), route_operators(args.tau, m0, args.samples),
                                   rtol=0, atol=2e-13)
        print("Phase coefficients reproduce the direct two-tick route amplitudes.")
    else:
        print("Spatial boundary: periodic lattice of the specified side length.")
    count_reunions(coefficients, args.reunions)


if __name__ == "__main__":
    main()
