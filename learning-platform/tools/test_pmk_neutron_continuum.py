from fractions import Fraction
from math import expm1, fsum, pi
from random import Random
from unittest import TestCase

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS
from pmk_meson_handoff import LightProduct
from pmk_muon_decay_timing import sample_decay_refresh
from pmk_neutron_beta_spectrum import BETA_ENDPOINT_ELECTRON_UNITS, beta_spectrum_weights
from pmk_neutron_continuum import (
    LEAN_NEUTRON_CLOUD,
    NEUTRON_RADIATIVE_INTEGRAL,
    neutron_axial_coupling,
    neutron_continuum_rate,
    neutron_pion_cloud,
    sample_neutron_decay_refresh,
)
from pmk_neutron_route import prepare_neutron_singlet
from pmk_neutron_transition import (
    CoherentNeutronConstituentHandoff,
    NeutronConstituentHandoff,
    NeutronProducts,
    SpinFlavourNeutronHandoff,
    SpinFlavourNeutronState,
    neutron_transition,
    sample_timed_neutron_transition,
    undo_neutron_transition,
)
from pmk_nucleon_spin_flavour import NEUTRON, PROTON, inner, project_neutron, raise_isospin
from pmk_wire_schedule import WireLabel


DAUGHTERS = NeutronProducts(
    LightProduct('proton', 1, ('proton start', 7)),
    LightProduct('electron', -1, ('electron start', 11)),
    LightProduct('electron antineutrino', 0, ('antineutrino start', 19)),
)


class NeutronContinuumTests(TestCase):
    def test_pion_cloud_dresses_the_canonical_spin_flavour_projection(self) -> None:
        bare = project_neutron(NEUTRON).axial
        self.assertEqual(bare, Fraction(5, 3))
        confined = float(bare) * LEAN_NEUTRON_CLOUD.spin_fraction
        self.assertAlmostEqual(confined, 1.3766666666666667, places=14)
        dressed = neutron_axial_coupling()
        self.assertLess(1.2842, dressed)
        self.assertLess(dressed, 1.2844)
        self.assertAlmostEqual(dressed - confined, -0.09237380570105524, places=13)
        self.assertAlmostEqual(1 / neutron_continuum_rate(), 868.1178706758913, places=10)

    def test_recalculates_the_confinement_and_cloud_inputs(self) -> None:
        fitted = neutron_pion_cloud()
        self.assertAlmostEqual(fitted.spin_fraction, 0.82599876, places=8)
        self.assertAlmostEqual(fitted.spacing_fm, 0.69086, places=5)
        for integral, expected in zip(fitted[2:], (616.63, 332.77, 185.69), strict=True):
            self.assertAlmostEqual(integral, expected, delta=0.02)
        self.assertAlmostEqual(1 / neutron_continuum_rate(fitted), 868.8162, delta=0.005)

        fixed = neutron_pion_cloud(spacing_fm=LEAN_NEUTRON_CLOUD.spacing_fm)
        for integral, expected in zip(fixed[2:], (614.01, 331.20, 184.73), strict=True):
            self.assertAlmostEqual(integral, expected, delta=0.02)
        self.assertAlmostEqual(1 / neutron_continuum_rate(fixed), 868.4025, delta=0.005)

    def test_lifetime_from_lean_inputs_and_bounds(self) -> None:
        lifetime = 1 / neutron_continuum_rate()
        # Propagate the input bounds used by NeutronContinuum.seconds_bounds
        # and neutronLifetimeContinuumCompleteSeconds_bounds.
        lower = 2 * 1.28808866e-21 * pi**3 / (3.0456507e-12**2 * 0.9711904 * 5.94906 * 1.7172603821806052)
        upper = 2 * 1.28808867e-21 * pi**3 / (3.0456453e-12**2 * 0.9711723 * 5.9475 * 1.7169975855077189)
        self.assertLess(867.9, lower)
        self.assertLess(lower, lifetime)
        self.assertLess(lifetime, upper)
        self.assertLess(upper, 868.3)

    def test_samples_the_continuum_rate_with_the_shared_timer(self) -> None:
        rate = neutron_continuum_rate()
        refresh_seconds = 0.01
        first_refresh = sample_neutron_decay_refresh(Random(43), refresh_seconds=refresh_seconds)
        self.assertEqual(first_refresh, sample_decay_refresh(
            Random(43), rate_per_second=rate, refresh_seconds=refresh_seconds,
        ))

        rng = Random(43)
        count = 20_000
        refreshes = (sample_neutron_decay_refresh(rng, refresh_seconds=refresh_seconds) for _ in range(count))
        observed = fsum(refreshes) * refresh_seconds / count
        expected = refresh_seconds / -expm1(-rate * refresh_seconds)
        self.assertAlmostEqual(observed, expected, delta=4 * expected / count**0.5)

    def test_timed_handoff_preserves_the_three_products_and_reverses(self) -> None:
        amplitudes = {1: {LIVE_CARRIERS[0]: 3 + 4j, LIVE_CARRIERS[1]: 2j}, 0: {RECORD_CARRIERS[0]: 5}}
        inputs = (amplitudes, -23, (91, -8))
        rng = Random(43)
        reference = Random(43)
        for _ in range(1000):
            timed = sample_timed_neutron_transition(*inputs, DAUGHTERS, rng=rng, scale=7, refresh_seconds=0.01)
            self.assertEqual(timed.refresh, sample_neutron_decay_refresh(reference, refresh_seconds=0.01))
            self.assertIs(timed.transition.products, DAUGHTERS)
            self.assertEqual(undo_neutron_transition(timed.transition, scale=7), (*inputs, DAUGHTERS))
        self.assertEqual(rng.getstate(), reference.getstate())

    def test_timed_constituent_handoff_restores_the_full_neutron(self) -> None:
        wires = (WireLabel(1, 'up', False, 2), WireLabel(1, 'down', True, 3), WireLabel(1, 'down', False, 7))
        positions = ((1, 0, 1), (2, 3, -2), (-1, 3, 3))
        neutron = prepare_neutron_singlet(wires, positions, {(0, 3, 7): 0.5 + 0.5j, (6, 2, 5): -0.5 + 0.5j})
        inputs = ({1: {LIVE_CARRIERS[0]: 3 + 4j}, 0: {RECORD_CARRIERS[0]: 5}}, -23, (91, -8))
        for changed_leg in (1, 2):
            with self.subTest(changed_leg=changed_leg):
                options = {'scale': 7, 'refresh_seconds': 0.01}
                baseline = sample_timed_neutron_transition(*inputs, DAUGHTERS, rng=Random(16), **options)
                timed = sample_timed_neutron_transition(
                    *inputs, DAUGHTERS, rng=Random(16), constituents=NeutronConstituentHandoff(neutron, changed_leg, (0, 2)),
                    **options,
                )
                transition = timed.transition
                self.assertEqual((timed.refresh, transition.crossing, transition.products),
                                 (baseline.refresh, baseline.transition.crossing, baseline.transition.products))
                expected_wires = tuple(wire._replace(active=not wire.active,
                                                     protocol='up' if leg == changed_leg else wire.protocol)
                                       for leg, wire in enumerate(wires))
                self.assertEqual(transition.proton.wires, expected_wires)
                self.assertEqual((transition.proton.charge, transition.proton.junction),
                                 (transition.products.proton.charge, neutron.junction))
                self.assertEqual(transition.proton.amplitudes,
                                 {mode: -value for mode, value in neutron.amplitudes.items()})
                self.assertEqual(undo_neutron_transition(transition, scale=7), (*inputs, DAUGHTERS, neutron))


        with self.assertRaisesRegex(ValueError, 'down constituent'):
            neutron_transition(*inputs, DAUGHTERS, scale=7,
                               constituents=NeutronConstituentHandoff(neutron, 0, (0, 2)))

    def test_coherent_isospin_raise_uses_both_down_legs_and_inverts(self) -> None:
        wires = (WireLabel(1, 'down', True, 3), WireLabel(1, 'up', False, 2), WireLabel(1, 'down', False, 7))
        neutron = prepare_neutron_singlet(wires, ((1, 0, 1), (2, 3, -2), (-1, 3, 3)),
                                          {(0, 3, 7): 0.5 + 0.5j, (6, 2, 5): -0.5 + 0.5j})
        inputs = ({1: {LIVE_CARRIERS[0]: 3 + 4j}, 0: {RECORD_CARRIERS[0]: 5}}, -23, (91, -8))
        exchange = (0, 2)
        options = {'scale': 7, 'refresh_seconds': 0.01}
        baseline = sample_timed_neutron_transition(*inputs, DAUGHTERS, rng=Random(16), **options)
        timed = sample_timed_neutron_transition(
            *inputs, DAUGHTERS, rng=Random(16), constituents=CoherentNeutronConstituentHandoff(neutron, exchange), **options,
        )
        transition = timed.transition
        self.assertEqual((timed.refresh, transition.crossing, transition.products),
                         (baseline.refresh, baseline.transition.crossing, baseline.transition.products))
        first, second = transition.proton.components
        self.assertEqual([tuple(wire.protocol for wire in term.wires) for term in (first, second)],
                         [('up', 'up', 'down'), ('down', 'up', 'up')])
        self.assertEqual(first.amplitudes, {mode: -value for mode, value in neutron.amplitudes.items()})
        self.assertEqual(first.amplitudes, second.amplitudes)
        total = fsum(abs(value * transition.proton.normalization) ** 2
                     for term in (first, second) for value in term.amplitudes.values())
        self.assertAlmostEqual(total, 1, places=14)
        expected = (*inputs, DAUGHTERS, neutron)
        self.assertEqual(undo_neutron_transition(transition, scale=7), expected)
        reordered = transition._replace(proton=transition.proton._replace(components=(second, first)))
        self.assertEqual(undo_neutron_transition(reordered, scale=7), expected)

        out_of_phase = second._replace(amplitudes={mode: -value for mode, value in second.amplitudes.items()})
        inconsistent = transition._replace(proton=transition.proton._replace(components=(first, out_of_phase)))
        with self.assertRaisesRegex(ValueError, 'agree on the full neutron state'):
            undo_neutron_transition(inconsistent, scale=7)

    def test_lean_spin_flavour_matrix_elements_and_full_decay_inverse(self) -> None:
        self.assertEqual((inner(PROTON, PROTON), inner(NEUTRON, NEUTRON)), (72, 72))
        self.assertEqual(inner(PROTON, raise_isospin(NEUTRON)), 72)
        self.assertEqual(inner(PROTON, raise_isospin(NEUTRON, axial=True)), 120)

        # d-up, d-down, u-up in Lean's base-four ordering.
        basis = tuple(Fraction(index == 13) for index in range(64))
        vector = raise_isospin(basis)
        axial = raise_isospin(basis, axial=True)
        self.assertEqual({index: a for index, a in enumerate(vector) if a}, {12: 1, 9: 1})
        self.assertEqual({index: a for index, a in enumerate(axial) if a}, {12: 1, 9: -1})

        wires = (WireLabel(1, 'up', False, 2), WireLabel(1, 'down', True, 3), WireLabel(1, 'down', False, 7))
        neutron = prepare_neutron_singlet(wires, ((1, 0, 1), (2, 3, -2), (-1, 3, 3)),
                                          {(0, 3, 7): 0.5 + 0.5j, (6, 2, 5): -0.5 + 0.5j})
        inputs = ({1: {LIVE_CARRIERS[0]: 3 + 4j}, 0: {RECORD_CARRIERS[0]: 5}}, -23, (91, -8))
        # The all-spin-up udd basis component is orthogonal to Lean's seed
        # and invisible to both projections onto its spin-up proton.
        for remainder in (0, Fraction(1, 7)):
            state = tuple(amplitude + (remainder if index == 5 else 0) for index, amplitude in enumerate(NEUTRON))
            cloud = neutron_pion_cloud()
            timed = sample_timed_neutron_transition(
                *inputs, DAUGHTERS, rng=Random(16), scale=7, refresh_seconds=0.01,
                constituents=SpinFlavourNeutronHandoff(neutron, (0, 2), state), cloud=cloud,
            )
            self.assertEqual(timed.refresh, sample_decay_refresh(
                Random(16), rate_per_second=neutron_continuum_rate(cloud), refresh_seconds=0.01,
            ))
            transition = timed.transition
            projection = transition.projection
            self.assertEqual((projection.vector, projection.axial), (1, Fraction(5, 3)))
            self.assertEqual({index: a for index, a in enumerate(projection.residual) if a},
                             {5: remainder} if remainder else {})
            self.assertEqual(len(transition.proton.components), 2)
            self.assertEqual(undo_neutron_transition(transition, scale=7),
                             (*inputs, DAUGHTERS, SpinFlavourNeutronState(neutron, state)))

    def test_corrected_beta_kernel_matches_lean_continuum_integral(self) -> None:
        endpoint = BETA_ENDPOINT_ELECTRON_UNITS
        count = 20_000
        width = (endpoint - 1) / count
        integral = width * fsum(
            beta_spectrum_weights(1 + (i + 0.5) * width)[2] for i in range(count)
        )
        self.assertAlmostEqual(integral, NEUTRON_RADIATIVE_INTEGRAL, delta=0.0001314)
        born, coulomb, corrected = beta_spectrum_weights(1)
        self.assertEqual(born, 0)
        self.assertGreater(corrected, coulomb)
        self.assertGreater(coulomb, 0)
        self.assertEqual(beta_spectrum_weights(endpoint), (0, 0, 0))

    def test_handoff_rejects_wrong_charge_and_species(self) -> None:
        inputs = ({0: {}, 1: {}}, 0, ())
        with self.assertRaisesRegex(ValueError, 'electric charge'):
            neutron_transition(*inputs, DAUGHTERS._replace(
                electron=DAUGHTERS.electron._replace(charge=0),
            ), scale=1)
        with self.assertRaisesRegex(ValueError, 'proton, electron, and electron antineutrino'):
            neutron_transition(*inputs, DAUGHTERS._replace(
                electron_antineutrino=DAUGHTERS.electron_antineutrino._replace(name='muon antineutrino'),
            ), scale=1)
