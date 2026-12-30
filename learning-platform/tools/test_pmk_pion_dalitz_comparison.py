"""Continuum kinematics and matrix-element comparisons for the two Dalitz channels.

Single Dalitz uses Husek et al. (arXiv:1809.01153, Eq. 2) with a constant
form factor. Double Dalitz uses the pointlike tree-level pseudoscalar
amplitude of Barker et al. (arXiv:hep-ph/0210174, Sec. II and Appendix C).
"""

from itertools import product
from math import exp, hypot, isfinite, log, sqrt
from random import Random
from typing import NamedTuple
from unittest import TestCase

import numpy as np
from numpy.typing import ArrayLike

from pmk_muon_decay import ELECTRON_MASS_MEV, FourMomentum, isotropic_direction
from pmk_pion_transition import NEUTRAL_PION_MASS_MEV


_PAULI = np.array((((0, 1), (1, 0)), ((0, -1j), (1j, 0)), ((1, 0), (0, -1))))
_METRIC = np.array((1, -1, -1, -1))
_AXES = np.eye(3)


class DoubleDalitzWeights(NamedTuple):
    incoherent: np.ndarray
    coherent: np.ndarray
    proposal_density: np.ndarray


def _pair_mass_squared(pair: np.ndarray) -> np.ndarray:
    return np.sum(pair**2 * _METRIC, axis=-1)


def _spatial_current(electron: np.ndarray, positron: np.ndarray, mass: np.ndarray) -> np.ndarray:
    # Dirac-basis u and v have their large components in opposite blocks.
    # The spatial part of u-bar gamma v uses the off-diagonal alpha matrices.
    e_norm = np.sqrt(electron[..., 0] + mass)
    p_norm = np.sqrt(positron[..., 0] + mass)
    e_sigma = np.einsum('...k,kab->...ab', electron[..., 1:], _PAULI)
    p_sigma = np.einsum('...k,kab->...ab', positron[..., 1:], _PAULI)
    norm = (e_norm * p_norm)[..., None, None, None]
    return norm * _PAULI + (e_sigma[..., None, :, :] @ _PAULI @ p_sigma[..., None, :, :]) / norm


def double_dalitz_weights(momenta: ArrayLike) -> DoubleDalitzWeights:
    """Spin-sum both diagrams and their coherent difference, individually or in batches."""
    points = np.asarray(momenta, dtype=float)
    parent_mass = points[..., :, 0].sum(axis=-1)
    e1, p1, e2, p2 = np.moveaxis(points / parent_mass[..., None, None], -2, 0)
    mass = ELECTRON_MASS_MEV / parent_mass
    q12, q34, q14, q32 = e1 + p1, e2 + p2, e1 + p2, e2 + p1
    direct_prop = 1 / (_pair_mass_squared(q12) * _pair_mass_squared(q34))
    exchange_prop = 1 / (_pair_mass_squared(q14) * _pair_mass_squared(q32))
    # In the parent rest frame the pseudoscalar vertex reduces to
    # q dot (J1 cross J2). Keep the same external spin order in both diagrams.
    direct = np.einsum(
        '...ij,...iab,...jcd->...abcd', np.cross(q12[..., None, 1:], _AXES),
        _spatial_current(e1, p1, mass), _spatial_current(e2, p2, mass),
    ) * direct_prop[..., None, None, None, None]
    exchange = np.einsum(
        '...ij,...iad,...jcb->...abcd', np.cross(q14[..., None, 1:], _AXES),
        _spatial_current(e1, p2, mass), _spatial_current(e2, p1, mass),
    ) * exchange_prop[..., None, None, None, None]
    spin_axes = (-4, -3, -2, -1)
    incoherent = np.sum(abs(direct)**2 + abs(exchange)**2, axis=spin_axes)
    coherent = np.sum(abs(direct - exchange)**2, axis=spin_axes)
    return DoubleDalitzWeights(incoherent, coherent, direct_prop + exchange_prop)


def double_dalitz_observables(momenta: ArrayLike) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return low and high pair masses (MeV) and the cosine of twice the plane angle."""
    e1, p1, e2, p2 = np.moveaxis(np.asarray(momenta, dtype=float), -2, 0)
    s12, s34 = _pair_mass_squared(e1 + p1), _pair_mass_squared(e2 + p2)
    s14, s32 = _pair_mass_squared(e1 + p2), _pair_mass_squared(e2 + p1)
    crossed = s14 * s32 < s12 * s34
    first, second = np.where(crossed, s14, s12), np.where(crossed, s32, s34)
    first_normal = np.cross(e1[..., 1:], np.where(crossed[..., None], p2[..., 1:], p1[..., 1:]))
    second_normal = np.cross(e2[..., 1:], np.where(crossed[..., None], p1[..., 1:], p2[..., 1:]))
    scale = np.linalg.norm(first_normal, axis=-1) * np.linalg.norm(second_normal, axis=-1)
    cosine = np.divide(np.sum(first_normal * second_normal, axis=-1), scale,
                       out=np.full_like(scale, np.nan), where=scale > 0)
    return np.sqrt(np.minimum(first, second)), np.sqrt(np.maximum(first, second)), 2 * cosine**2 - 1


class DalitzMomenta(NamedTuple):
    electron: FourMomentum
    positron: FourMomentum
    photon: FourMomentum


class DoubleDalitzMomenta(NamedTuple):
    first_electron: FourMomentum
    first_positron: FourMomentum
    second_electron: FourMomentum
    second_positron: FourMomentum


def _boost_lepton_pair(
    pair_mass: float, pair_energy: float, momentum: float, axis: tuple[float, ...],
    direction: tuple[float, float, float],
) -> tuple[FourMomentum, FourMomentum]:
    """Boost an electron and positron along the moving pair's axis."""
    beta = sqrt(max(0, 1 - (2 * ELECTRON_MASS_MEV / pair_mass)**2))
    cosine = sum(a * d for a, d in zip(axis, direction, strict=True))
    momenta = []
    for sign in (1, -1):
        energy = (pair_energy + sign * momentum * beta * cosine) / 2
        parallel = (sign * (pair_energy - pair_mass) * beta * cosine + momentum) / 2
        spatial = (sign * pair_mass * beta * d / 2 + parallel * a for d, a in zip(direction, axis, strict=True))
        momenta.append(FourMomentum(energy, *spatial))
    return momenta[0], momenta[1]


def sample_dalitz_momenta(
    rng: Random, *, mass_mev: float, photon_direction: tuple[float, float, float],
) -> DalitzMomenta:
    """Draw the massive lepton pair and boost it opposite the real photon."""
    if not isfinite(mass_mev) or mass_mev <= 2 * ELECTRON_MASS_MEV:
        raise ValueError('Dalitz decay requires a finite pion mass above the two-electron threshold.')
    length = hypot(*photon_direction)
    if len(photon_direction) != 3 or not isfinite(length) or not length:
        raise ValueError('Supply a finite, nonzero three-dimensional photon direction.')
    axis = tuple(component / length for component in photon_direction)
    threshold = (2 * ELECTRON_MASS_MEV / mass_mev)**2
    log_threshold = log(threshold)
    beta_max = sqrt(1 - threshold)
    while True:
        # A log-uniform proposal supplies the spectrum's 1/x factor,
        # where x is the lepton-pair invariant mass squared / pion mass squared.
        x = exp(log_threshold * rng.random())
        beta = sqrt(max(0, 1 - threshold / x))
        direction = isotropic_direction(rng)
        cosine = sum(a * d for a, d in zip(axis, direction, strict=True))
        # y in the cited formula equals beta times this cosine. The factor
        # beta is the Jacobian from y to the rest-frame angle.
        angular = (1 + (beta * cosine)**2 + threshold / x) / 2
        weight = ((1 - x) / (1 - threshold))**3 * (beta / beta_max) * angular
        if rng.random() < weight:
            break

    photon_energy = mass_mev * (1 - x) / 2
    pair_energy = mass_mev * (1 + x) / 2
    pair_mass = mass_mev * sqrt(x)
    pair = _boost_lepton_pair(pair_mass, pair_energy, -photon_energy, axis, direction)
    return DalitzMomenta(*pair, FourMomentum(photon_energy, *(photon_energy * a for a in axis)))


def sample_double_dalitz_momenta(
    rng: Random, *, mass_mev: float, pair_direction: tuple[float, float, float],
    log_pair_masses: bool = False,
) -> DoubleDalitzMomenta:
    """Draw phase space, optionally with a log-uniform proposal for the pair masses squared."""
    threshold = 2 * ELECTRON_MASS_MEV
    if not isfinite(mass_mev) or mass_mev <= 2 * threshold:
        raise ValueError('Double Dalitz decay requires a finite pion mass above the four-electron threshold.')
    length = hypot(*pair_direction)
    if len(pair_direction) != 3 or not isfinite(length) or not length:
        raise ValueError('Supply a finite, nonzero three-dimensional pair direction.')
    axis = tuple(component / length for component in pair_direction)
    minimum = threshold / mass_mev
    maximum = 1 - minimum
    recoil_max = sqrt(1 - (2 * minimum)**2)
    beta_max_squared = 1 - (minimum / maximum)**2
    low, high = (log(minimum), log(maximum)) if log_pair_masses else (minimum**2, maximum**2)
    to_mass_fraction = exp if log_pair_masses else sqrt
    while True:
        # The three two-body phase-space factors apply to either mass proposal.
        first = to_mass_fraction(rng.uniform(low, high))
        second = to_mass_fraction(rng.uniform(low, high))
        if first + second >= 1:
            continue
        recoil = sqrt((1 - (first + second)**2) * (1 - (first - second)**2))
        beta_product = sqrt(max(0, 1 - (minimum / first)**2) * max(0, 1 - (minimum / second)**2))
        if rng.random() < (recoil / recoil_max) * (beta_product / beta_max_squared):
            break

    momentum = mass_mev * recoil / 2
    first_mass, second_mass = first * mass_mev, second * mass_mev
    first_pair = _boost_lepton_pair(first_mass, hypot(first_mass, momentum), momentum, axis,
                                   isotropic_direction(rng))
    second_pair = _boost_lepton_pair(second_mass, hypot(second_mass, momentum), -momentum, axis,
                                    isotropic_direction(rng))
    return DoubleDalitzMomenta(*first_pair, *second_pair)


def sample_weighted_double_dalitz_momenta(
    rng: Random, *, mass_mev: float, pair_direction: tuple[float, float, float],
) -> DoubleDalitzMomenta:
    """Sample the coherent spin sum, using the supplied axis for the proposal pairs."""
    while True:
        momenta = sample_double_dalitz_momenta(rng, mass_mev=mass_mev, pair_direction=pair_direction,
                                               log_pair_masses=True)
        weights = double_dalitz_weights(momenta)
        # For each diagram the transverse current spin sum is bounded by 2s
        # for pair mass squared s. The vertex has two transverse components,
        # so |D|² <= 8 |q|²/(s1 s2). Apply |D-X|² <= 2(|D|²+|X|²).
        ceiling = 4 * (1 - (4 * ELECTRON_MASS_MEV / mass_mev)**2) * weights.proposal_density
        if weights.coherent > ceiling * (1 + 1e-10):
            raise ArithmeticError('Double-Dalitz matrix element exceeded the sampling envelope.')
        if rng.random() * ceiling < weights.coherent:
            # Equal mixing of the two positron labellings implements the
            # summed proposal for indistinguishable four-body final states.
            if rng.random() < 0.5:
                return DoubleDalitzMomenta(momenta.first_electron, momenta.second_positron,
                                           momenta.second_electron, momenta.first_positron)
            return momenta


class DalitzComparisonTests(TestCase):
    def test_dalitz_momenta_are_on_shell_and_conserve_four_momentum(self) -> None:
        rng = Random(2026)
        mass = NEUTRAL_PION_MASS_MEV
        for direction in ((1, 0, 0), (2, -3, 6)):
            for _ in range(200):
                electron, positron, photon = sample_dalitz_momenta(rng, mass_mev=mass, photon_direction=direction)
                self.assertGreater(photon.energy, 0)
                self.assertLess(photon.energy, mass / 2)
                self.assertGreaterEqual(electron.energy, ELECTRON_MASS_MEV)
                self.assertGreaterEqual(positron.energy, ELECTRON_MASS_MEV)
                for measured, expected in zip((electron.mass_squared, positron.mass_squared, photon.mass_squared),
                                              (ELECTRON_MASS_MEV**2, ELECTRON_MASS_MEV**2, 0), strict=True):
                    self.assertAlmostEqual(measured, expected, places=10)
                total = (sum(components) for components in zip(electron, positron, photon, strict=True))
                for observed, expected in zip(total, (mass, 0, 0, 0), strict=True):
                    self.assertAlmostEqual(observed, expected, places=12)

    def test_double_dalitz_momenta_are_on_shell_and_conserve_four_momentum(self) -> None:
        rng = Random(2026)
        for mass, direction in product((NEUTRAL_PION_MASS_MEV, 4.01 * ELECTRON_MASS_MEV), ((1, 0, 0), (2, -3, 6))):
            for _ in range(100):
                momenta = sample_double_dalitz_momenta(rng, mass_mev=mass, pair_direction=direction)
                for momentum in momenta:
                    self.assertGreaterEqual(momentum.energy, ELECTRON_MASS_MEV)
                    self.assertAlmostEqual(momentum.mass_squared, ELECTRON_MASS_MEV**2, places=10)
                total = tuple(map(sum, zip(*momenta, strict=True)))
                for observed, expected in zip(total, (mass, 0, 0, 0), strict=True):
                    self.assertAlmostEqual(observed, expected, places=12)

    def test_double_dalitz_matrix_is_label_symmetric_and_changes_the_distributions(self) -> None:
        rng = Random(821)
        settings = {'mass_mev': NEUTRAL_PION_MASS_MEV, 'pair_direction': (0, 0, 1)}
        flat = np.asarray([sample_double_dalitz_momenta(rng, **settings) for _ in range(4_000)])
        proposed = np.asarray([sample_double_dalitz_momenta(rng, log_pair_masses=True, **settings)
                               for _ in range(8_000)])
        scores = double_dalitz_weights(proposed)
        for order in ((0, 3, 2, 1), (2, 1, 0, 3)):
            swapped = double_dalitz_weights(proposed[:128, order, :])
            np.testing.assert_allclose(swapped.coherent, scores.coherent[:128], rtol=1e-9)
            swapped_observables = double_dalitz_observables(proposed[:128, order, :])
            np.testing.assert_allclose(swapped_observables, np.array(double_dalitz_observables(proposed[:128])),
                                       rtol=1e-9, atol=1e-12)
        # Rotate all three spatial axes by the same cyclic permutation.
        rotated = double_dalitz_weights(proposed[:128, :, (0, 2, 3, 1)])
        np.testing.assert_allclose(rotated.coherent, scores.coherent[:128], rtol=1e-9)
        coherent = scores.coherent / scores.proposal_density
        incoherent = scores.incoherent / scores.proposal_density
        self.assertTrue(np.any(coherent > incoherent))
        self.assertTrue(np.any(coherent < incoherent))
        self.assertAlmostEqual(coherent.mean() / incoherent.mean() - 1, -0.036 / 3.456, delta=0.006)
        flat_means = np.mean(double_dalitz_observables(flat), axis=1)
        matrix_means = np.average(double_dalitz_observables(proposed), axis=1, weights=coherent)
        self.assertTrue(np.all(matrix_means[:2] < flat_means[:2]))
        self.assertLess(matrix_means[2], -0.05)

    def test_matrix_weighted_sampler_returns_on_shell_products(self) -> None:
        rng = Random(17)
        for _ in range(12):
            momenta = sample_weighted_double_dalitz_momenta(
                rng, mass_mev=NEUTRAL_PION_MASS_MEV, pair_direction=(2, -3, 6),
            )
            for momentum in momenta:
                self.assertAlmostEqual(momentum.mass_squared, ELECTRON_MASS_MEV**2, delta=1e-9)
            np.testing.assert_allclose(np.sum(momenta, axis=0), (NEUTRAL_PION_MASS_MEV, 0, 0, 0), atol=1e-10)
