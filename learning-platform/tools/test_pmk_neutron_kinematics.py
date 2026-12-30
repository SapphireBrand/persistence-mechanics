"""Comparison-only neutron recoil, angular sampling, and soft-photon split."""

from math import atanh, exp, fsum, hypot, isfinite, log, pi, sqrt
from random import Random
from typing import NamedTuple
from unittest import TestCase

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS
from pmk_meson_handoff import LightProduct
from pmk_muon_decay import FourMomentum, isotropic_direction
from pmk_neutron_beta_spectrum import ALPHA, PROTON_MASS_ELECTRON_UNITS, beta_spectrum_weights
from pmk_neutron_continuum import ELECTRON_MASS_MEV
from pmk_neutron_transition import NeutronProducts, neutron_transition, undo_neutron_transition


# Midpoints of the pinned Lean CompositeMasses proton_value and neutron_value bounds.
PROTON_MASS_MEV = PROTON_MASS_ELECTRON_UNITS * ELECTRON_MASS_MEV
NEUTRON_MASS_MEV = 1838.68366205 * ELECTRON_MASS_MEV
ELECTRON_ENDPOINT_MEV = (
    (NEUTRON_MASS_MEV - PROTON_MASS_MEV) * (NEUTRON_MASS_MEV + PROTON_MASS_MEV) + ELECTRON_MASS_MEV**2
) / (2 * NEUTRON_MASS_MEV)

_SPECIES = (('proton', 1, PROTON_MASS_MEV), ('electron', -1, ELECTRON_MASS_MEV),
            ('electron antineutrino', 0, 0.0))


class DecayProduct(NamedTuple):
    name: str
    charge: int
    momentum: FourMomentum


class NeutronKinematics(NamedTuple):
    proton: DecayProduct
    electron: DecayProduct
    electron_antineutrino: DecayProduct


class RadiativeNeutronKinematics(NamedTuple):
    proton: DecayProduct
    electron: DecayProduct
    electron_antineutrino: DecayProduct
    photon: DecayProduct


NeutronFinalState = NeutronKinematics | RadiativeNeutronKinematics


def sample_beta_electron_energy(rng: Random, *, endpoint: float, proton_mass: float) -> float:
    """Sample the corrected neutron electron energy in electron-mass units."""
    if not isfinite(endpoint) or endpoint <= 1 or not isfinite(proton_mass) or proton_mass <= 0:
        raise ValueError('The endpoint must exceed the electron mass and the proton mass must be positive.')
    # Bound the positive terms in Sirlin's function over the energy interval.
    # The Coulomb factor times p is <= p + 2 pi alpha E, and E*(E0-E) <= E0²/4.
    delta_max = endpoint - 1
    beta_max = sqrt((1 - 1 / endpoint) * (1 + 1 / endpoint))
    ratio_max = atanh(beta_max) / beta_max
    log_term_max = max(0.0, delta_max / 3 - 1.5 + log(2 * delta_max))
    sirlin_upper = (3 * log(proton_mass) - 0.75 + 4 * (ratio_max - 1) * log_term_max
                    + ratio_max * (2 * (1 + beta_max**2) + delta_max**2 / 6))
    envelope = (1 + ALPHA * sirlin_upper / (2 * pi)) * (1 + 2 * pi * ALPHA) * endpoint**4 / 16
    while True:
        energy = rng.uniform(1.0, endpoint)
        _, _, corrected = beta_spectrum_weights(energy, endpoint, proton_mass)
        if rng.random() * envelope < corrected:
            return energy


def sample_neutron_products(rng: Random, *, beta_weighted: bool = False) -> NeutronKinematics:
    """Sample the three on-shell products, optionally with the corrected electron spectrum."""
    endpoint = ELECTRON_ENDPOINT_MEV
    electron_mass = ELECTRON_MASS_MEV
    max_momentum = sqrt((endpoint - electron_mass) * (endpoint + electron_mass))
    min_denominator = NEUTRON_MASS_MEV - endpoint - max_momentum
    weighted_energy = None
    if beta_weighted:
        weighted_energy = electron_mass * sample_beta_electron_energy(
            rng, endpoint=endpoint / electron_mass, proton_mass=PROTON_MASS_MEV / electron_mass,
        )
    while True:
        energy = weighted_energy if weighted_energy is not None else rng.uniform(electron_mass, endpoint)
        momentum = sqrt((energy - electron_mass) * (energy + electron_mass))
        electron_p = tuple(momentum * a for a in isotropic_direction(rng))
        nu_axis = isotropic_direction(rng)
        projection = fsum(p * a for p, a in zip(electron_p, nu_axis, strict=True))
        denominator = NEUTRON_MASS_MEV - energy + projection
        nu_energy = NEUTRON_MASS_MEV * (endpoint - energy) / denominator

        if beta_weighted:
            # The electron energy is already drawn. Retain the conditional
            # angular Jacobian at this energy from the exact recoil map.
            acceptance = ((NEUTRON_MASS_MEV - energy - momentum) / denominator)**2
        else:
            # The joint phase-space density is proportional to
            # |p_e| E_nu / denominator in these variables.
            acceptance = (momentum / max_momentum * (endpoint - energy) / (endpoint - electron_mass)
                          * (min_denominator / denominator)**2)
        if rng.random() < acceptance:
            break

    nu_p = tuple(nu_energy * a for a in nu_axis)
    proton_p = tuple(-(p + k) for p, k in zip(electron_p, nu_p, strict=True))
    momenta = (
        FourMomentum(hypot(PROTON_MASS_MEV, *proton_p), *proton_p),
        FourMomentum(energy, *electron_p),
        FourMomentum(nu_energy, *nu_p),
    )
    proton, electron, antineutrino = (
        DecayProduct(name, charge, kinematics)
        for (name, charge, _), kinematics in zip(_SPECIES, momenta, strict=True)
    )
    return NeutronKinematics(proton, electron, antineutrino)


def resolve_neutron_photon(
    products: NeutronKinematics, rng: Random, *, cutoff_mev: float,
) -> NeutronFinalState:
    """Resolve at most one soft photon at fixed observed electron four-momentum."""
    if not isfinite(cutoff_mev) or cutoff_mev <= 0:
        raise ValueError('The photon energy cutoff must be finite and positive.')
    electron = products.electron.momentum
    momentum = hypot(*electron[1:])
    available = NEUTRON_MASS_MEV * (ELECTRON_ENDPOINT_MEV - electron.energy)
    recoil_energy = NEUTRON_MASS_MEV - electron.energy
    photon_max = available / (recoil_energy - momentum)
    if photon_max <= cutoff_mev or momentum == 0:
        return products

    # Heavy-proton soft kernel: alpha/(2*pi) dlog(E_gamma) dcos(theta)
    # times beta^2 sin^2(theta)/(1 - beta cos(theta))^2. Its angular
    # maximum occurs at cos(theta) = beta. Rejecting the one proposal
    # assigns the complementary probability to the unresolved branch.
    beta_squared = (momentum / electron.energy)**2
    angular_max = (momentum / ELECTRON_MASS_MEV)**2
    log_span = log(photon_max) - log(cutoff_mev)
    proposal_probability = ALPHA / pi * angular_max * log_span
    if proposal_probability > 1:
        raise ValueError('The photon cutoff is too small for the single-photon approximation.')
    if rng.random() >= proposal_probability:
        return products
    photon_axis = isotropic_direction(rng)
    projection = fsum(p * a for p, a in zip(electron[1:], photon_axis, strict=True))
    beta_cosine = projection / electron.energy
    angular_weight = (beta_squared - beta_cosine**2) / (1 - beta_cosine)**2
    photon_energy = exp(log(cutoff_mev) + log_span * rng.random())
    remaining = available - photon_energy * (recoil_energy + projection)
    if remaining <= 0 or rng.random() * angular_max >= angular_weight:
        return products

    # Keep the antineutrino direction and solve the proton mass-shell
    # equation for the antineutrino energy after removing the photon.
    photon_p = tuple(photon_energy * a for a in photon_axis)
    pair_recoil = tuple(p + k for p, k in zip(electron[1:], photon_p, strict=True))
    old_nu = products.electron_antineutrino.momentum
    nu_axis = tuple(p / old_nu.energy for p in old_nu[1:])
    denominator = recoil_energy - photon_energy + fsum(
        p * a for p, a in zip(pair_recoil, nu_axis, strict=True)
    )
    nu_energy = remaining / denominator
    nu_p = tuple(nu_energy * a for a in nu_axis)
    proton_p = tuple(-(p + k) for p, k in zip(pair_recoil, nu_p, strict=True))
    return RadiativeNeutronKinematics(
        products.proton._replace(momentum=FourMomentum(hypot(PROTON_MASS_MEV, *proton_p), *proton_p)),
        products.electron,
        products.electron_antineutrino._replace(momentum=FourMomentum(nu_energy, *nu_p)),
        DecayProduct('photon', 0, FourMomentum(photon_energy, *photon_p)),
    )


def _assert_conserves(test: TestCase, products: NeutronFinalState) -> None:
    test.assertEqual(sum(product.charge for product in products), 0)
    species = _SPECIES
    if isinstance(products, RadiativeNeutronKinematics):
        species += (('photon', 0, 0.0),)
    for product, (name, charge, mass) in zip(products, species, strict=True):
        test.assertEqual((product.name, product.charge), (name, charge))
        test.assertGreater(product.momentum.energy, 0)
        test.assertAlmostEqual(product.momentum.mass_squared, mass**2, delta=1e-9)
    total = tuple(map(fsum, zip(*(product.momentum for product in products))))
    for observed, expected in zip(total, (NEUTRON_MASS_MEV, 0, 0, 0), strict=True):
        test.assertAlmostEqual(observed, expected, delta=1e-11)


class NeutronKinematicsComparisonTests(TestCase):
    def test_three_body_recoil_conserves_four_momentum(self) -> None:
        for weighted in (False, True):
            rng = Random(43)
            for _ in range(1000):
                products = sample_neutron_products(rng, beta_weighted=weighted)
                self.assertLess(products.electron.momentum.energy, ELECTRON_ENDPOINT_MEV)
                _assert_conserves(self, products)

    def test_soft_photon_split_keeps_the_inclusive_electron_energy_and_reverses(self) -> None:
        inputs = ({1: {LIVE_CARRIERS[0]: 3 + 4j}, 0: {RECORD_CARRIERS[0]: 5}}, -23, (91, -8))
        cutoff = 0.014
        photons = 0
        for seed in range(6000):
            rng = Random(seed)
            inclusive = sample_neutron_products(rng, beta_weighted=True)
            resolved = resolve_neutron_photon(inclusive, rng, cutoff_mev=cutoff)
            self.assertEqual(resolved.electron, inclusive.electron)
            if not isinstance(resolved, RadiativeNeutronKinematics):
                self.assertEqual(resolved, inclusive)
                continue
            photons += 1
            self.assertGreaterEqual(resolved.photon.momentum.energy, cutoff)
            _assert_conserves(self, resolved)

            # The three comparison momenta can be supplied as starts. The
            # explicit photon is retained by this comparison outside the handoff.
            daughters = NeutronProducts(*(LightProduct(*product) for product in resolved[:3]))
            transition = neutron_transition(*inputs, daughters, scale=7)
            *restored, starts = undo_neutron_transition(transition, scale=7)
            self.assertEqual(tuple(restored), inputs)
            self.assertEqual(tuple(starts) + (resolved.photon,), resolved)
        self.assertGreater(photons, 0)

    def test_weighted_electron_energy_matches_the_spectrum_at_the_recoil_endpoint(self) -> None:
        endpoint = ELECTRON_ENDPOINT_MEV / ELECTRON_MASS_MEV
        grid = [1 + (endpoint - 1) * (i + 0.5) / 2000 for i in range(2000)]
        weights = [beta_spectrum_weights(energy, endpoint, PROTON_MASS_ELECTRON_UNITS)[2] for energy in grid]
        prediction = ELECTRON_MASS_MEV * fsum(e * w for e, w in zip(grid, weights, strict=True)) / fsum(weights)
        rng = Random(47)
        count = 8000
        observed = fsum(sample_neutron_products(rng, beta_weighted=True).electron.momentum.energy
                        for _ in range(count)) / count
        self.assertAlmostEqual(observed, prediction, delta=0.01)
