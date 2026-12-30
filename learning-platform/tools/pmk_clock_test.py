"""Compare a moving two-state phase clock with the relativistic prediction.

Both components travel at the same group velocity. The aligned-walk
comparison uses the light-band axis dispersion of WilsonRoots.lean with
FixedWalk.lean's bare rates. Two separate detunings supply the rest gaps
for a surrogate two-state clock. Rates come from the Hamiltonian bands.
"""

from __future__ import annotations

import argparse
from math import cos, hypot, isfinite, pi, sin, sqrt

from pmk_cycle import PERIOD


CURVATURE = (1 + 2 * sqrt(2)) / 3


def lattice_band(momentum: float, detuning: float) -> tuple[float, float]:
    """Return the light-band energy and its momentum derivative (c = 1)."""
    delta = detuning - 2 * CURVATURE * sin(momentum / 2) ** 2
    scale = hypot(delta, 0.5)
    gap = delta**2 / (scale + 0.5)
    kinetic = sin(momentum)
    energy = hypot(kinetic, gap)
    velocity = kinetic * (cos(momentum) - CURVATURE * gap * delta / scale) / energy
    return energy, velocity


def lattice_phase_rate(mass: float, speed: float) -> float:
    """Find the low-momentum branch at the target speed, then return E - v k."""
    if speed == 0:
        return mass

    detuning = sqrt(mass * (mass + 1))
    lower = 0.0
    for step in range(1, 4097):
        upper = step * pi / 8192
        if lattice_band(upper, detuning)[1] >= speed:
            break
        lower = upper
    else:
        raise ValueError(f"speed {speed:g} was not reached on the scanned axis for mass {mass:g}")

    for _ in range(50):
        middle = (lower + upper) / 2
        if lattice_band(middle, detuning)[1] < speed:
            lower = middle
        else:
            upper = middle

    momentum = (lower + upper) / 2
    return lattice_band(momentum, detuning)[0] - speed * momentum


def relativistic_phase_rate(mass: float, speed: float) -> float:
    """Read phase along x = vt for a continuum relativistic mode."""
    momentum = mass * speed / sqrt(1 - speed**2)
    return hypot(mass, momentum) - speed * momentum


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ticks", type=int, default=1000 * PERIOD)
    parser.add_argument("--masses", type=float, nargs=2, default=(0.01, 0.012))
    parser.add_argument("--speeds", type=float, nargs="+", default=(0, 0.3, 0.6, 0.8, 0.95))
    args = parser.parse_args()
    low, high = args.masses
    if args.ticks < 1 or not (0 < low < high and isfinite(high)):
        parser.error("Use a positive tick count and two increasing positive finite masses.")
    if any(not 0 <= speed < 1 for speed in args.speeds):
        parser.error("Speeds must be in [0, 1), in units of c.")

    rest_gap = high - low
    rest_cycles = args.ticks * rest_gap / (2 * pi)
    print(f"{args.ticks} synchronized substrate ticks, {rest_cycles:.6f} internal cycles at rest")
    print(f"{'v/c':>6} {'SR rate/rest':>14} {'Lattice rate/rest':>18}"
          f" {'SR cycles':>12} {'Lattice cycles':>16}")
    for speed in args.speeds:
        sr_gap = relativistic_phase_rate(high, speed) - relativistic_phase_rate(low, speed)
        try:
            lattice_gap = lattice_phase_rate(high, speed) - lattice_phase_rate(low, speed)
        except ValueError as error:
            parser.error(str(error))
        print(f"{speed:6.3f} {sr_gap / rest_gap:14.6f} {lattice_gap / rest_gap:18.6f}"
              f" {rest_cycles * sr_gap / rest_gap:12.6f}"
              f" {rest_cycles * lattice_gap / rest_gap:16.6f}")


if __name__ == "__main__":
    main()
