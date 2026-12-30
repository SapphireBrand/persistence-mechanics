"""Lattice inputs for the neutron axial coupling.

Based on Kate Meyer's Apache-2.0 physicslib tools/confined_carrier.py and
tools/carrier_pion_cloud.py at 94c5198b9d7042f38492867377943b826d962a3e.
The default uses the original seeded directions for uniformly smeared cells.
Deterministic angular quadrature is available as a convergence check.
"""

from functools import cache
from itertools import product
from math import isfinite, pi, sqrt
from typing import NamedTuple

import numpy as np
from numpy.polynomial.legendre import leggauss
from numpy.polynomial.polynomial import polyval3d

from pmk_bound_clock import ALPHA, BETA, WALL_HOP


_HBAR_C = 197.3269804  # MeV fm
_PION_MASS = 139.570411  # MeV
_DELTA_GAP = 4.5 * pi * 43 * 0.51099895  # MeV
_PROTON_RADIUS = 0.841  # fm, dressed charge radius


class CarrierPionCloud(NamedTuple):
    spin_fraction: float
    spacing_fm: float
    j_nn: float
    j_nd: float
    j_dd: float


@cache
def _confined_carrier() -> tuple[float, float, np.ndarray]:
    """Diagonalize the 3³ hard-wall carrier and select its spin-up ground mode."""
    sites = tuple(product(range(-1, 2), repeat=3))
    indices = {site: index for index, site in enumerate(sites)}
    hamiltonian = np.kron(np.eye(len(sites), dtype=complex), 3 * BETA + WALL_HOP)
    for index, site in enumerate(sites):
        source = slice(8 * index, 8 * (index + 1))
        for axis, alpha in enumerate(ALPHA):
            neighbour = tuple(value + int(coordinate == axis) for coordinate, value in enumerate(site))
            other = indices.get(neighbour)
            if other is not None:
                target = slice(8 * other, 8 * (other + 1))
                hop = -(BETA + 1j * alpha) / 2
                hamiltonian[target, source] = hop
                hamiltonian[source, target] = hop.conj().T

    energies, vectors = np.linalg.eigh(hamiltonian)
    ground = energies[energies > 1e-9][0]
    doublet = vectors[:, np.isclose(energies, ground, atol=1e-7)]
    spin_z = -1j * ALPHA[0] @ ALPHA[1]
    projected = doublet.conj().T @ np.kron(np.eye(len(sites)), spin_z) @ doublet
    _, spin_vectors = np.linalg.eigh(projected)
    mode = (doublet @ spin_vectors[:, -1]).reshape(len(sites), 8)
    spin_density = np.einsum('si,ij,sj->s', mode.conj(), spin_z, mode).real
    density = np.sum(abs(mode) ** 2, axis=1)
    coordinates = np.array(sites)
    # The ground-state spin density is even in each coordinate. Its Fourier
    # transform is a polynomial in the three cosines on this 3-site grid.
    cube = spin_density.reshape(3, 3, 3)
    if any(not np.allclose(cube, np.flip(cube, axis=axis), atol=1e-12) for axis in range(3)):
        raise ValueError('The confined spin density must be reflection symmetric.')
    weights = np.zeros((2, 2, 2))
    np.add.at(weights, tuple(abs(coordinates).T), spin_density)
    radius_squared = density @ np.sum(coordinates ** 2, axis=1)
    return float(spin_density.sum()), float(radius_squared), weights


@cache
def _smeared_form_factor(angular_order: int | None, radial_points: int) -> tuple[np.ndarray, np.ndarray]:
    """Average the squared spin transform and uniform-cell factor over angles."""
    if angular_order is None:
        directions = np.random.default_rng(1).normal(size=(3000, 3))
        directions /= np.linalg.norm(directions, axis=1)[:, None]
        angular_weights = np.full(len(directions), 1 / len(directions))
    else:
        nodes, weights = leggauss(angular_order)
        z = (nodes + 1) / 2
        phi = (nodes + 1) * pi / 4
        transverse = np.sqrt(1 - z**2)[:, None]
        directions = np.stack((transverse * np.cos(phi), transverse * np.sin(phi),
                               np.broadcast_to(z[:, None], (angular_order, angular_order))), axis=-1).reshape(-1, 3)
        angular_weights = np.outer(weights, weights).ravel() / 4
    _, _, spin_weights = _confined_carrier()
    wave_numbers = np.linspace(0, 40, radial_points)
    form_factor = np.empty_like(wave_numbers)
    for start in range(0, radial_points, 128):
        section = slice(start, start + 128)
        momentum = wave_numbers[section, None, None] * directions[None, :, :]
        cosines = np.moveaxis(np.cos(momentum), -1, 0)
        spin = polyval3d(*cosines, spin_weights)
        cell = np.prod(np.sinc(momentum / (2 * pi)), axis=-1)
        form_factor[section] = np.sum((spin * cell) ** 2 * angular_weights, axis=1)
    return wave_numbers, form_factor


@cache
def carrier_pion_cloud(
    f_pi_mev: float, *, spacing_fm: float | None = None, angular_order: int | None = None, radial_points: int = 2401,
) -> CarrierPionCloud:
    """Compute the cloud at a supplied spacing or fit it to the dressed proton radius."""
    if not isfinite(f_pi_mev) or f_pi_mev <= 0:
        raise ValueError('The pion decay constant must be positive and finite.')
    if spacing_fm is not None and (not isfinite(spacing_fm) or spacing_fm <= 0):
        raise ValueError('The cube spacing must be positive and finite.')
    if radial_points < 3 or (angular_order is not None and angular_order < 1):
        raise ValueError('Expected at least three radial points and a positive angular order.')
    spin, radius_squared, _ = _confined_carrier()
    wave_numbers, form_factor = _smeared_form_factor(angular_order, radial_points)
    coupling = 8 / (3 * f_pi_mev**2)

    def at_spacing(spacing):
        k = wave_numbers * _HBAR_C / spacing
        omega = np.sqrt(k**2 + _PION_MASS**2)
        gaps = (omega, omega + _DELTA_GAP)
        weight = k**4 * form_factor / (4 * pi**2 * omega)
        j_nn, j_nd, j_dd = (float(np.trapezoid(weight / (gaps[i] * gaps[j]), k))
                           for i, j in ((0, 0), (0, 1), (1, 1)))
        core_radius_squared = (2 / 3) * radius_squared * spacing**2
        dressed_radius_squared = core_radius_squared
        # The N and Delta clouds carry respective pion charge fractions 2/3
        # and -1/3, with spin–flavour norms 25/16 and 2.
        for gap, pion_charge in zip(gaps, (coupling * j_nn * (25 / 16) * (2 / 3),
                                           coupling * j_dd * 2 * (-1 / 3)), strict=True):
            radial = k * np.sqrt(form_factor / omega) / gap
            derivative = np.gradient(radial, k)
            pion_radius_squared = (_HBAR_C**2 * np.trapezoid(k**2 * derivative**2 + 2 * radial**2, k)
                                   / np.trapezoid(k**2 * radial**2, k))
            dressed_radius_squared += pion_charge * (pion_radius_squared - core_radius_squared)
        return sqrt(dressed_radius_squared), (j_nn, j_nd, j_dd)

    if spacing_fm is not None:
        return CarrierPionCloud(spin, spacing_fm, *at_spacing(spacing_fm)[1])

    lower, upper = 0.35, 1.2
    if not at_spacing(lower)[0] < _PROTON_RADIUS < at_spacing(upper)[0]:
        raise ValueError('The dressed charge radius must be bracketed by the spacing interval.')
    while upper - lower > 1e-7:
        midpoint = (lower + upper) / 2
        if at_spacing(midpoint)[0] < _PROTON_RADIUS:
            lower = midpoint
        else:
            upper = midpoint
    spacing = (lower + upper) / 2
    return CarrierPionCloud(spin, spacing, *at_spacing(spacing)[1])
