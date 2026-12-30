"""Test two wave bands of one finite aligned-root walk as a moving clock.

The walk uses the ordered roots, bare rates, and two-wall coin in Lean's
RootTick, WilsonRoots, and FixedWalk. The test samples one spatial axis.
"""

from __future__ import annotations

import argparse
from math import pi, sqrt
from typing import NamedTuple

import numpy as np


# Clifford matrices in a chiral basis, with the wall hop in the basis of
# RecordLabels.hop_eq. The coordinate order is (x, y, z).
I2 = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
BETA_SPIN = np.kron(X, I2)
ALPHA_SPIN = tuple(np.kron(Z, sigma) for sigma in (X, Y, Z))
BETA = np.kron(I2, BETA_SPIN)
ALPHA = tuple(np.kron(I2, matrix) for matrix in ALPHA_SPIN)
HOP = np.kron(np.array([[0, 0], [-1, 0]]), I2)
WALL_HOP = np.block([[np.zeros((4, 4)), HOP], [HOP.T, np.zeros((4, 4))]])
I4 = np.eye(4, dtype=complex)
AXIAL_ROOTS = ((0, 0, -1), (0, -1, 0), (-1, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
SILENT_ROOTS = (
    (0, -1, -1), (-1, 0, -1), (-1, -1, 0), (1, 0, -1),
    (0, 1, -1), (1, -1, 0), (-1, 1, 0), (0, -1, 1),
    (-1, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1),
)
ROOT_DISPLACEMENTS = AXIAL_ROOTS * 2 + SILENT_ROOTS
ROOT_CLOCK_READINGS = (1,) * 6 + (-1,) * 6 + (0,) * 12
BARE_ROOT_RATES = (1 / 12, 1 / 12, sqrt(2) / 12)


class RootRotation(NamedTuple):
    clock_reading: int | None
    displacement: tuple[int, int, int]
    angle: float | np.ndarray

    def direction_alpha(self) -> np.ndarray:
        length = sqrt(sum(component**2 for component in self.displacement))
        return sum(component * matrix for component, matrix in
                   zip(self.displacement, ALPHA_SPIN, strict=True)) / length

    def spin_matrix(self, momentum: np.ndarray) -> np.ndarray:
        """The root rotation on one wall in the momentum representation."""
        phase = (momentum @ self.displacement)[..., None, None]
        symbol = np.cos(phase) * BETA_SPIN - np.sin(phase) * self.direction_alpha()
        return np.cos(self.angle) * I4 + 1j * np.sin(self.angle) * symbol

    def link_coefficient(self) -> np.ndarray:
        """The oriented link coefficient on one wall."""
        return (BETA_SPIN + 1j * self.direction_alpha()) / 2

    def apply_periodic(self, field: np.ndarray, *, link_phases: np.ndarray | None = None) -> np.ndarray:
        """Apply the two-ended root rotation to a periodic projected field."""
        coefficient = self.link_coefficient()
        ahead = np.roll(field, tuple(-n for n in self.displacement), axis=(0, 1, 2))
        behind = np.roll(field, self.displacement, axis=(0, 1, 2))
        if link_phases is not None:
            # U(x,x+r) transports the forward neighbor into x. The reverse
            # hop uses the conjugate of the outgoing link at x-r.
            ahead = ahead * link_phases[..., None]
            reverse = np.roll(link_phases.conj(), self.displacement, axis=(0, 1, 2))
            behind = behind * reverse[..., None]
        # Each wall uses the same spin coefficient. The complete hop is
        # C ψ(x+r) + C† ψ(x-r), with the same inputs for both reads.
        spin_shape = (*field.shape[:-1], 2, 4)
        hop = ahead.reshape(spin_shape) @ coefficient.T + behind.reshape(spin_shape) @ coefficient.conj()
        return np.cos(self.angle) * field + 1j * np.sin(self.angle) * hop.reshape(field.shape)


class OnsiteUpdate(NamedTuple):
    tau: float
    m0: float

    def apply_periodic(self, field: np.ndarray) -> np.ndarray:
        """Apply the two-wall update independently at every site."""
        return field @ onsite_coin(self.tau, self.m0).T


def _half_rotations(
    forward: float | np.ndarray, backward: float | np.ndarray, silent: float | np.ndarray,
) -> tuple[RootRotation, ...]:
    angles = (forward,) * 6 + (backward,) * 6 + (silent,) * 12
    return tuple(RootRotation(reading, displacement, angle)
                 for reading, displacement, angle in zip(
                     ROOT_CLOCK_READINGS, ROOT_DISPLACEMENTS, angles, strict=True))


def root_tick_program(
    tau: float, m0: float, *, rates: tuple[float, float, float] = BARE_ROOT_RATES,
) -> tuple[RootRotation | OnsiteUpdate, ...]:
    """Return the 49 RootTick operations in execution order.

    Rates are for the forward, backward, and clock-silent root families.
    Each root operation uses half its angle in each of the two passes.
    """
    forward, backward, silent = rates
    half = _half_rotations(-forward * tau / 2, -backward * tau / 2, -silent * tau / 2)
    return (*half, OnsiteUpdate(tau, m0), *reversed(half))


def periodic_spinor_field(field: np.ndarray) -> np.ndarray:
    """Read a nonempty periodic field with four spinor components per wall."""
    result = np.asarray(field, dtype=complex)
    if result.ndim != 4 or result.shape[-1] != 8 or not all(result.shape[:3]):
        raise ValueError('Expected a nonempty periodic field with shape (nx, ny, nz, 8).')
    return result


def apply_root_tick_periodic(
    field: np.ndarray, tau: float, m0: float, *, rates: tuple[float, float, float] = BARE_ROOT_RATES,
) -> np.ndarray:
    """Execute RootTick on a nonempty periodic (nx, ny, nz, 8) field.

    The last axis holds four spinor components per wall. This is the
    projected spatial walk. The instructions carry no refresh slot numbers.
    """
    result = periodic_spinor_field(field)
    for operation in root_tick_program(tau, m0, rates=rates):
        result = operation.apply_periodic(result)
    return result


def walk_tick(momentum: np.ndarray, tau: float, m0: float) -> np.ndarray:
    """Evaluate RootTick at momenta (k, 0, 0)."""
    k = np.asarray(momentum)
    return walk_tick_3d(np.stack((k, np.zeros_like(k), np.zeros_like(k)), axis=-1), tau, m0)


def walk_tick_3d(momentum: np.ndarray, tau: float, m0: float) -> np.ndarray:
    """Evaluate RootTick with three spatial momentum components."""
    return walk_tick_with_angles(momentum, -tau / 24, -sqrt(2) * tau / 24, tau, m0)


def walk_tick_with_angles(
    momentum: np.ndarray, axial_angle: float | np.ndarray,
    silent_angle: float | np.ndarray, tau: float, m0: float,
) -> np.ndarray:
    """Evaluate the ordered root product with separate angles for two counters."""
    k = np.asarray(momentum)
    # Reuse each half-rotation matrix in both passes for momentum batches.
    forward = backward = I4
    for operation in _half_rotations(axial_angle, axial_angle, silent_angle):
        factor = operation.spin_matrix(k)
        forward = forward @ factor
        backward = factor @ backward
    coin = onsite_coin(tau, m0)
    # Every root acts through the same spin block on both walls.
    coin_blocks = coin.reshape(2, 4, 2, 4).transpose(0, 2, 1, 3)
    blocks = forward[..., None, None, :, :] @ coin_blocks @ backward[..., None, None, :, :]
    return blocks.swapaxes(-3, -2).reshape((*blocks.shape[:-4], 8, 8))


def onsite_coin(tau: float, m0: float) -> np.ndarray:
    """Evaluate the two-wall on-site update in the chiral basis."""
    energies, vectors = np.linalg.eigh(WALL_HOP - m0 * BETA)
    return (vectors * np.exp(-1j * tau * energies)) @ vectors.conj().T


def bands(ticks: np.ndarray, tau: float) -> tuple[np.ndarray, np.ndarray]:
    eigenvalues, vectors = np.linalg.eig(ticks)
    energies = -np.angle(eigenvalues) / tau
    order = np.argsort(energies, axis=-1)
    return np.take_along_axis(energies, order, axis=-1), np.take_along_axis(
        vectors, order[..., None, :], axis=-1
    )


def matching_momenta(speed: float, tau: float, m0: float) -> list[float]:
    """Find the first low-momentum crossing for each positive-energy band."""
    if speed == 0:
        return [0.0, 0.0]
    grid = np.linspace(0, 1, 513)
    energies, _ = bands(walk_tick(grid, tau, m0), tau)
    matches = []
    for band in (4, 6):
        def velocity(k: float) -> float:
            h = 1e-5
            energies, _ = bands(walk_tick(np.array([k - h, k + h]), tau, m0), tau)
            return float((energies[1, band] - energies[0, band]) / (2 * h))

        slopes = np.diff(energies[:, band]) / np.diff(grid)
        crossings = np.flatnonzero(slopes >= speed)
        if not len(crossings):
            raise ValueError(f"band {band} cannot reach speed {speed:g} on the sampled axis")
        index = crossings[0]
        low = grid[max(index - 1, 0)]
        high = grid[index + 1]
        for _ in range(28):
            middle = (low + high) / 2
            if velocity(middle) < speed:
                low = middle
            else:
                high = middle
        if abs(velocity((low + high) / 2) - speed) > 1e-5:
            raise ValueError(f"could not bracket a smooth speed crossing for band {band}")
        matches.append(float((low + high) / 2))
    return matches


def packet_spread(
    momentum: np.ndarray, ticks: np.ndarray, vectors: np.ndarray, center: float,
    band: int, steps: int, distance: float,
) -> tuple[tuple[float, float], tuple[float, float]]:
    """Measure the center and rms width before and after repeated ticks."""
    sites = len(momentum)
    central_index = int(np.argmin(abs(momentum - center)))
    subspace, _ = np.linalg.qr(vectors[:, :, band:band + 2])
    reference = subspace[central_index, :, 0]
    initial = (subspace @ (subspace.conj().swapaxes(-1, -2) @ reference[:, None]))[..., 0]
    initial *= np.exp(-0.5 * ((momentum - center) / 0.003)**2)[:, None]
    evolved = (np.linalg.matrix_power(ticks, steps) @ initial[..., None])[..., 0]

    def profile(state: np.ndarray, origin: float) -> tuple[float, float]:
        probability = np.sum(abs(np.fft.ifft(state, axis=0))**2, axis=1)
        x = (np.arange(sites) - origin + sites / 2) % sites - sites / 2
        center = np.average(x, weights=probability)
        width = sqrt(np.average((x - center)**2, weights=probability))
        return float(origin + center), width

    return profile(initial, 0), profile(evolved, distance)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--speed", type=float, default=0.3)
    parser.add_argument("--steps", type=int, default=16384)
    parser.add_argument("--tau", type=float, default=0.1)
    args = parser.parse_args()
    if not 0 <= args.speed < 1 or args.steps < 1 or not 0 < args.tau <= 1:
        parser.error("Use speed in [0, 1), positive steps, and tau in (0, 1].")

    m0 = 1 + sqrt(2) - 0.2
    try:
        momenta = matching_momenta(args.speed, args.tau, m0)
    except ValueError as error:
        parser.error(str(error))
    energies, _ = bands(walk_tick(np.array([0, *momenta]), args.tau, m0), args.tau)
    rest_gap = energies[0, 6] - energies[0, 4]
    moving_gap = energies[2, 6] - energies[1, 4] - args.speed * (momenta[1] - momenta[0])
    print(f"Same update for both bands: tau={args.tau:g}, m0={m0:.6f}")
    print(f"v/c={args.speed:g}, rest gap={rest_gap:.6f}, moving rate/rest={moving_gap/rest_gap:.6f}")
    print(f"Relativistic rate/rest={sqrt(1 - args.speed**2):.6f}")

    samples = 2 * pi * np.fft.fftfreq(8192)
    ticks = walk_tick(samples, args.tau, m0)
    _, vectors = bands(ticks, args.tau)
    distance = args.speed * args.steps * args.tau
    for label, band, center in zip(("Light", "Heavy"), (4, 6), momenta, strict=True):
        before, after = packet_spread(samples, ticks, vectors, center, band, args.steps, distance)
        measured_speed = (after[0] - before[0]) / (args.steps * args.tau)
        print(f"{label} band: k={center:.6f}, packet speed={measured_speed:.6f}, "
              f"rms width {before[1]:.3f} -> {after[1]:.3f} sites after {args.steps} updates")


if __name__ == "__main__":
    main()
