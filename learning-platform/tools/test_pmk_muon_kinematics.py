"""Comparison-only momentum models for muon and antimuon decay."""

from math import acosh, expm1, fsum, hypot, isclose, isfinite, log, pi, sqrt
from random import Random
from typing import NamedTuple
from unittest import TestCase

from pmk_muon_decay import (
    ELECTRON_MASS_MEV, MUON_MASS_MEV, FourMomentum, MuonDaughterStarts, MuonDecayEvent,
    PositiveMuonDecay, PositiveMuonDecayEvent, Spinor, isotropic_direction, muon_decay,
    undo_muon_decay_event,
)


_MASSLESS_ENDPOINT_MEV = (MUON_MASS_MEV**2 - ELECTRON_MASS_MEV**2) / (2 * MUON_MASS_MEV)


class DecayMomenta(NamedTuple):
    electron: FourMomentum
    muon_neutrino: FourMomentum
    electron_antineutrino: FourMomentum


class RadiativeDecayMomenta(NamedTuple):
    electron: FourMomentum
    muon_neutrino: FourMomentum
    electron_antineutrino: FourMomentum
    photon: FourMomentum


MuonDecayMomenta = DecayMomenta | RadiativeDecayMomenta


def sample_muon_decay_momenta(rng: Random) -> DecayMomenta:
    """Sample unweighted Lorentz-invariant phase space in the muon rest frame."""
    parent, electron_mass = MUON_MASS_MEV, ELECTRON_MASS_MEV
    endpoint = (parent**2 + electron_mass**2) / (2 * parent)

    # Factor dPhi_3 into the two 2-body measures and d(m_pair**2).
    # The massless pair contributes a constant and d(m_pair**2)/dE_e
    # is constant, so the electron energy density is proportional to |p_e|.
    while True:
        energy = rng.uniform(electron_mass, endpoint)
        momentum = sqrt((energy - electron_mass) * (energy + electron_mass))
        if energy < endpoint and rng.random() * _MASSLESS_ENDPOINT_MEV < momentum:
            break

    # The electron recoils along -axis. Generate one neutrino direction in
    # the pair rest frame, then boost both back along axis. Use E_pair and
    # |p_pair| directly so the boost stays well conditioned near m_pair = 0.
    axis = isotropic_direction(rng)
    direction = isotropic_direction(rng)
    alignment = fsum(a * d for a, d in zip(axis, direction))
    pair_energy = parent - energy
    pair_mass = sqrt(2 * parent * (endpoint - energy))
    electron = FourMomentum(energy, *(-momentum * a for a in axis))
    neutrinos = []
    for sign in (1, -1):
        neutrino_energy = (pair_energy + sign * momentum * alignment) / 2
        boost = (momentum + sign * (pair_energy - pair_mass) * alignment) / 2
        spatial = (sign * pair_mass * d / 2 + boost * a for a, d in zip(axis, direction))
        neutrinos.append(FourMomentum(neutrino_energy, *spatial))
    muon_neutrino, electron_antineutrino = neutrinos
    return DecayMomenta(electron, muon_neutrino, electron_antineutrino)


def _polarization(spinor: Spinor) -> tuple[float, float, float]:
    up, down = spinor
    components = (up.real, up.imag, down.real, down.imag)
    scale = max(map(abs, components))
    if scale == 0 or not all(map(isfinite, components)):
        raise ValueError('The muon spinor must be finite and nonzero.')
    # Rescale before taking products so very small or large amplitudes are safe.
    up = complex(up.real / scale, up.imag / scale)
    down = complex(down.real / scale, down.imag / scale)
    up_squared, down_squared = abs(up)**2, abs(down)**2
    norm_squared = up_squared + down_squared
    coherence = 2 * up.conjugate() * down
    return (coherence.real / norm_squared, coherence.imag / norm_squared,
            (up_squared - down_squared) / norm_squared)


def sample_weak_muon_decay_momenta(rng: Random, *, muon_spinor: Spinor | None = None) -> DecayMomenta:
    """Sample tree-level V-A in the muon rest frame. None selects an unpolarized ensemble."""
    polarization = _polarization(muon_spinor) if muon_spinor is not None else None
    # The squared matrix element is proportional to
    # [(p_mu - m_mu*s) . p_antinu_e] * (p_e . p_nu_mu).
    # In the muon rest frame s = (0, polarization). The spin factor is
    # 1 + polarization . p_hat_antinu_e, with upper bound 2 for a pure spinor.
    while True:
        momenta = sample_muon_decay_momenta(rng)
        antineutrino = momenta.electron_antineutrino
        fraction = antineutrino.energy / _MASSLESS_ENDPOINT_MEV
        acceptance = 4 * fraction * (1 - fraction)
        if polarization is not None:
            alignment = fsum(s * p for s, p in zip(polarization, antineutrino[1:], strict=True))
            acceptance *= (1 + alignment / antineutrino.energy) / 2
        if rng.random() < acceptance:
            return momenta


def comparison_muon_decay(
    muon_spinor: Spinor, fine_word: int, records: tuple[int, ...],
    momenta: MuonDecayMomenta, *, scale: int,
) -> MuonDecayEvent:
    """Execute the crossing with a supplied, on-shell rest-frame momentum sample."""
    masses = (ELECTRON_MASS_MEV, 0.0, 0.0)
    if isinstance(momenta, RadiativeDecayMomenta):
        masses += (0.0,)
    for product, mass in zip(momenta, masses, strict=True):
        if not 0 < product.energy <= MUON_MASS_MEV or any(
            not isfinite(p) or abs(p) > MUON_MASS_MEV for p in product[1:]
        ):
            raise ValueError('Each product must have a finite four-momentum within the rest-frame energy budget.')
        if not isclose(product.mass_squared, mass**2, abs_tol=1e-9):
            raise ValueError('The product four-momenta must match their mass shells.')
    for components, expected in zip(zip(*momenta), (MUON_MASS_MEV, 0, 0, 0), strict=True):
        if not isclose(fsum(components), expected, rel_tol=0.0, abs_tol=1e-9):
            raise ValueError('The product four-momenta must sum to the muon at rest.')

    # The inclusive handoff carries three supplied starts. Retain any
    # explicit photon in the comparison record outside the handoff.
    starts = MuonDaughterStarts(*momenta[:3])
    return MuonDecayEvent(muon_decay(muon_spinor, fine_word, records, scale=scale), starts)


def sample_weak_muon_decay_event(
    muon_spinor: Spinor, fine_word: int, records: tuple[int, ...], *, rng: Random, scale: int,
) -> MuonDecayEvent:
    """Sample using the incoming spinor, then cross with those momenta as explicit inputs."""
    momenta = sample_weak_muon_decay_momenta(rng, muon_spinor=muon_spinor)
    return comparison_muon_decay(muon_spinor, fine_word, records, momenta, scale=scale)


def sample_weak_positive_muon_decay_event(
    muon_spinor: Spinor, fine_word: int, records: tuple[int, ...], *, rng: Random, scale: int,
) -> PositiveMuonDecayEvent:
    """Use the existing weak decay and apply CP in the common rest-frame spin basis."""
    momenta = sample_weak_muon_decay_momenta(rng, muon_spinor=muon_spinor)
    event = comparison_muon_decay(muon_spinor, fine_word, records, momenta, scale=scale)
    # Spin is axial. Reflect spatial momenta at fixed spin to get the
    # opposite angular asymmetry, and conjugate the three species labels.
    mirrored = MuonDaughterStarts(*(FourMomentum(p.energy, -p.px, -p.py, -p.pz) for p in momenta))
    return PositiveMuonDecayEvent(PositiveMuonDecay(*event.decay), mirrored)


ALPHA = 1 / 137.035999177
MIN_KINETIC_ENERGY_LOSS_FRACTION = 1e-3
_MAX_RETAINED = 1 - MIN_KINETIC_ENERGY_LOSS_FRACTION
_LOG_CUTOFF = log(MIN_KINETIC_ENERGY_LOSS_FRACTION)
_BETA = ALPHA / (2 * pi) * (2 * log(MUON_MASS_MEV / ELECTRON_MASS_MEV) - 1)
RESOLVED_PHOTON_PROBABILITY = _BETA * (-2 * _LOG_CUTOFF - _MAX_RETAINED - _MAX_RETAINED**2 / 2)


# First-order collinear comparison from Arbuzov, Czarnecki and Gaponenko
# (arXiv:hep-ph/0202102, Eqs. 9–10). Redistributes outgoing momenta and
# leaves the standalone lifetime clock independent of the comparison.
def radiate_muon_decay_momenta(born: DecayMomenta, rng: Random) -> MuonDecayMomenta:
    """Apply the normalized zero/one-photon kernel to a tree-level sample."""
    # The unresolved and virtual part of the plus kernel contributes the
    # complementary probability to the no-resolved-photon branch.
    if rng.random() >= RESOLVED_PHOTON_PROBABILITY:
        return born

    # Propose a retained fraction from 1/(1-z), then accept the numerator.
    while True:
        retained = -expm1(_LOG_CUTOFF * rng.random())
        if retained > 0 and rng.random() * 2 < 1 + retained**2:
            break

    electron = born.electron
    original_momentum = hypot(*electron[1:])
    axis = tuple(component / original_momentum for component in electron[1:])
    original_kinetic = electron.energy - ELECTRON_MASS_MEV
    electron_kinetic = retained * original_kinetic
    electron_energy = ELECTRON_MASS_MEV + electron_kinetic
    electron_momentum = sqrt(electron_kinetic * (electron_energy + ELECTRON_MASS_MEV))

    # Solve (p_mu - p_e - k_gamma)^2 = (p_mu - p_e_Born)^2 for a photon
    # parallel to the electron. Boost both neutrinos along that same axis.
    old_pair_minus = MUON_MASS_MEV - electron.energy + original_momentum
    new_pair_minus = MUON_MASS_MEV - electron_energy + electron_momentum
    photon_energy = MUON_MASS_MEV * (1 - retained) * original_kinetic / new_pair_minus
    boost = new_pair_minus / old_pair_minus
    cosh = (boost + 1 / boost) / 2
    sinh = (boost - 1 / boost) / 2
    neutrinos = []
    for neutrino in (born.muon_neutrino, born.electron_antineutrino):
        parallel = fsum(a * p for a, p in zip(axis, neutrino[1:], strict=True))
        shift = (cosh - 1) * parallel - sinh * neutrino.energy
        spatial = (p + shift * a for a, p in zip(axis, neutrino[1:], strict=True))
        neutrinos.append(FourMomentum(cosh * neutrino.energy - sinh * parallel, *spatial))
    nu_mu, anti_nu_e = neutrinos
    return RadiativeDecayMomenta(
        FourMomentum(electron_energy, *(electron_momentum * a for a in axis)),
        nu_mu, anti_nu_e,
        FourMomentum(photon_energy, *(photon_energy * a for a in axis)),
    )


ELECTRON_ENDPOINT = (MUON_MASS_MEV**2 + ELECTRON_MASS_MEV**2) / (2 * MUON_MASS_MEV)


def michel_integral(x: float) -> float:
    """Integrate the finite-mass Born Michel spectrum from x0 to x = E/E_max."""
    # For rho = 3/4 and eta = 0, the angle-integrated density is proportional
    # to sqrt(x^2 - x0^2) * (3x - 2x^2 - x0^2).
    x0 = ELECTRON_MASS_MEV / ELECTRON_ENDPOINT
    p = sqrt((x - x0) * (x + x0))
    return p**3 - x * p * (2 * x**2 + x0**2) / 4 + 3 * x0**4 * acosh(x / x0) / 4


def michel_forward_fraction(lower: float, upper: float) -> float:
    """Expected fraction along the spin hemisphere for polarized negative muons."""
    x0 = ELECTRON_MASS_MEV / ELECTRON_ENDPOINT
    # The coefficient of cos(theta) in the finite-mass Michel density.
    offset = 2 - sqrt(1 - x0**2)
    width = (upper - lower) / 1000
    points = (lower + (i + 0.5) * width for i in range(1000))
    anisotropic = width * fsum((x**2 - x0**2) * (offset - 2 * x) for x in points)
    isotropic = michel_integral(upper) - michel_integral(lower)
    return 0.5 + anisotropic / (4 * isotropic)


class MuonKinematicsComparisonTests(TestCase):
    def test_resolved_radiation_and_reversible_recoil(self) -> None:
        born_rng, photon_rng = Random(47), Random(48)
        inputs = ((1, 0), -23, (91, -8))
        count = 10000
        emitted = 0
        losses = 0.0
        for _ in range(count):
            born = sample_weak_muon_decay_momenta(born_rng, muon_spinor=inputs[0])
            momenta = radiate_muon_decay_momenta(born, photon_rng)
            loss = (born.electron.energy - momenta.electron.energy) / (born.electron.energy - ELECTRON_MASS_MEV)
            losses += loss
            if isinstance(momenta, RadiativeDecayMomenta):
                emitted += 1
                self.assertGreaterEqual(loss, MIN_KINETIC_ENERGY_LOSS_FRACTION)
                self.assertGreater(momenta.photon.energy, 0)
                self.assertAlmostEqual(momenta.photon.mass_squared, 0, delta=1e-10)
                electron_cosine = momenta.electron.pz / hypot(*momenta.electron[1:])
                self.assertAlmostEqual(electron_cosine, born.electron.pz / hypot(*born.electron[1:]), delta=1e-12)
                born_pair = tuple(map(fsum, zip(born.muon_neutrino, born.electron_antineutrino)))
                recoiling_pair = tuple(map(fsum, zip(momenta.muon_neutrino, momenta.electron_antineutrino)))
                self.assertAlmostEqual(born_pair[0]**2 - hypot(*born_pair[1:])**2,
                                       recoiling_pair[0]**2 - hypot(*recoiling_pair[1:])**2, delta=1e-10)
            event = comparison_muon_decay(*inputs, momenta, scale=7)
            self.assertEqual(undo_muon_decay_event(event, scale=7), (*inputs, MuonDaughterStarts(*momenta[:3])))

        # The first moment of the loss cancels the kernel's 1/(1-z) factor.
        limit = 1 - MIN_KINETIC_ENERGY_LOSS_FRACTION
        beta = ALPHA * (log((MUON_MASS_MEV / ELECTRON_MASS_MEV)**2) - 1) / (2 * pi)
        self.assertAlmostEqual(losses / count, beta * (limit + limit**3 / 3), delta=0.003)
        self.assertAlmostEqual(emitted / count, RESOLVED_PHOTON_PROBABILITY, delta=0.012)

    def test_sampled_phase_space(self) -> None:
        rng = Random(43)
        electron_mass = ELECTRON_MASS_MEV
        endpoint = ELECTRON_ENDPOINT
        cut = (electron_mass + endpoint) / 2

        def integrated_density(energy: float) -> float:
            return (energy * sqrt(energy**2 - electron_mass**2)
                    - electron_mass**2 * acosh(energy / electron_mass))

        expected_below_cut = integrated_density(cut) / integrated_density(endpoint)
        below_cut = 0
        count = 4000
        for _ in range(count):
            momenta = sample_muon_decay_momenta(rng)
            total = tuple(fsum(components) for components in zip(*momenta))
            for actual, expected in zip(total, (MUON_MASS_MEV, 0, 0, 0), strict=True):
                self.assertAlmostEqual(actual, expected, delta=1e-10)
            for product, mass_squared in zip(momenta, (electron_mass**2, 0, 0), strict=True):
                self.assertGreater(product.energy, 0)
                self.assertAlmostEqual(product.mass_squared, mass_squared, delta=1e-9)
            self.assertLess(momenta.electron.energy, endpoint)
            below_cut += momenta.electron.energy < cut
        self.assertAlmostEqual(below_cut / count, expected_below_cut, delta=0.025)

    def test_weak_energy_spectrum_and_crossing_inverse(self) -> None:
        rng = Random(43)
        count = 8000
        samples = [sample_weak_muon_decay_momenta(rng) for _ in range(count)]
        energies = sorted(p.electron.energy for p in samples)
        expected_normalization = michel_integral(1)
        max_cdf_error = 0.0
        for i, energy in enumerate(energies):
            expected_cdf = michel_integral(energy / ELECTRON_ENDPOINT) / expected_normalization
            max_cdf_error = max(max_cdf_error,
                                abs(expected_cdf - i / count), abs(expected_cdf - (i + 1) / count))
        self.assertLess(max_cdf_error, 0.02)

        # Swapping the neutrino labels leaves the electron spectrum invariant.
        # Check the distinct neutrino spectra to catch a swapped V-A weighting.
        mean_muon_neutrino = fsum(p.muon_neutrino.energy for p in samples) / count
        mean_electron_antineutrino = fsum(p.electron_antineutrino.energy for p in samples) / count
        self.assertAlmostEqual(mean_muon_neutrino, 0.35 * MUON_MASS_MEV, delta=0.5)
        self.assertAlmostEqual(mean_electron_antineutrino, 0.30 * MUON_MASS_MEV, delta=0.5)

        for momenta in samples:
            inputs = ((0.6, 0.8j), -23, (91, -8), momenta)
            result = comparison_muon_decay(*inputs, scale=7)
            self.assertEqual(undo_muon_decay_event(result, scale=7),
                             (*inputs[:3], MuonDaughterStarts(*momenta)))

    def test_polarized_energy_and_angle_distributions(self) -> None:
        x0 = ELECTRON_MASS_MEV / ELECTRON_ENDPOINT
        edges = (x0, 0.4, 0.8, 1.0)
        cases = (((1, 0), 3, 1), ((0, 1), 3, -1), ((1, 1j), 2, 1))
        count = 12000
        for seed, (spinor, component, sign) in enumerate(cases):
            with self.subTest(spinor=spinor):
                rng = Random(seed)
                counts = [0, 0, 0]
                forward = [0, 0, 0]
                cosine_sums = [0.0, 0.0, 0.0]
                for _ in range(count):
                    electron = sample_weak_muon_decay_momenta(rng, muon_spinor=spinor).electron
                    x = electron.energy / ELECTRON_ENDPOINT
                    bin_index = sum(x >= edge for edge in edges[1:-1])
                    momentum = sqrt(fsum(p**2 for p in electron[1:]))
                    cosine = sign * electron[component] / momentum
                    counts[bin_index] += 1
                    forward[bin_index] += cosine > 0
                    cosine_sums[bin_index] += cosine
                for i, (lower, upper) in enumerate(zip(edges, edges[1:])):
                    expected_fraction = (michel_integral(upper) - michel_integral(lower)) / michel_integral(1)
                    expected_forward = michel_forward_fraction(lower, upper)
                    self.assertAlmostEqual(counts[i] / count, expected_fraction, delta=0.02)
                    self.assertAlmostEqual(forward[i] / counts[i], expected_forward, delta=0.04)
                    self.assertAlmostEqual(cosine_sums[i] / counts[i], (4 / 3) * (expected_forward - 0.5),
                                           delta=0.05)

    def test_polarized_event_inverse_and_spinor_normalization(self) -> None:
        spinor = (1, 1j)
        expected_momenta = sample_weak_muon_decay_momenta(Random(13), muon_spinor=(3j, -3))
        event = sample_weak_muon_decay_event(spinor, -23, (91, -8), rng=Random(13), scale=7)
        self.assertEqual(undo_muon_decay_event(event, scale=7),
                         (spinor, -23, (91, -8), MuonDaughterStarts(*expected_momenta)))
        for invalid in ((0, 0), (float('nan'), 1)):
            with self.assertRaisesRegex(ValueError, 'finite and nonzero'):
                sample_weak_muon_decay_momenta(Random(13), muon_spinor=invalid)

    def test_crossing_retains_kinematics_and_rejects_invalid_total(self) -> None:
        momenta = sample_muon_decay_momenta(Random(15))
        inputs = ((0.6, 0.8j), -23, (91, -8), momenta)
        result = comparison_muon_decay(*inputs, scale=7)
        self.assertEqual(undo_muon_decay_event(result, scale=7),
                             (*inputs[:3], MuonDaughterStarts(*momenta)))

        # Flipping one component preserves the electron mass shell but
        # destroys the balance of the event's total momentum.
        electron = momenta.electron._replace(px=-momenta.electron.px)
        unbalanced = momenta._replace(electron=electron)
        with self.assertRaisesRegex(ValueError, 'sum to the muon at rest'):
            comparison_muon_decay(*inputs[:3], unbalanced, scale=7)

    def test_positive_muon_decay_mirrors_the_existing_polarized_sampler(self) -> None:
        spinor = (0.6 + 0.2j, -0.1j)
        negative = sample_weak_muon_decay_event(spinor, -17, (7, -4), rng=Random(4), scale=5)
        positive = sample_weak_positive_muon_decay_event(spinor, -17, (7, -4), rng=Random(4), scale=5)
        self.assertEqual([product.name for product in positive.decay.products],
                         ['positron', 'muon antineutrino', 'electron neutrino'])
        self.assertEqual(sum(product.charge for product in positive.decay.products), 1)
        self.assertEqual(positive.decay.positron_spinor, spinor)
        for before, after in zip(negative.daughter_starts, positive.daughter_starts, strict=True):
            self.assertEqual(after, (before.energy, -before.px, -before.py, -before.pz))
        self.assertEqual(undo_muon_decay_event(positive, scale=5),
                         (spinor, -17, (7, -4), positive.daughter_starts))
        for observed, expected in zip(map(sum, zip(*positive.daughter_starts, strict=True)),
                                      (MUON_MASS_MEV, 0, 0, 0), strict=True):
            self.assertAlmostEqual(observed, expected, places=10)
