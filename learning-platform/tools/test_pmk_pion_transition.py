from itertools import combinations, product
from math import exp, expm1, sqrt
from random import Random
from statistics import mean
from unittest import TestCase
from unittest.mock import patch

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS
from pmk_charged_pion_timing import CHARGED_PION_RATES, sample_charged_pion_decay_selection
from pmk_muon_decay import ELECTRON_MASS_MEV
from pmk_muon_decay_timing import HBAR_GEV_SECONDS, sample_decay_refresh
from pmk_pion_route import PionState, prepare_pion_component
from pmk_pion_transition import (
    ChargedPionMuonTransition, ChargedPionState, ChargedPionTransition, DalitzStarts,
    NeutralPionDalitzTransition, NeutralPionDoubleDalitzTransition,
    NeutralPionState, NeutralPionTransition,
    NeutralPionTwoPhotonTransition, PionProduct, charged_pion_transition, neutral_pion_branching_fractions,
    neutral_pion_dalitz_transition, neutral_pion_double_dalitz_transition, neutral_pion_transition,
    neutral_pion_two_photon_transition, neutral_pion_two_photon_width,
    sample_neutral_pion_decay_selection, sample_neutral_pion_two_photon_refresh, sample_timed_charged_pion_decay,
    sample_timed_neutral_pion_decay,
    sample_timed_neutral_pion_two_photon_transition,
    undo_charged_pion_transition, undo_neutral_pion_dalitz_transition, undo_neutral_pion_transition,
    undo_neutral_pion_two_photon_transition,
)
from pmk_wire_schedule import WireLabel


class NeutralPionTransitionTests(TestCase):
    def test_two_photon_handoff_reverses_with_supplied_records(self) -> None:
        up = prepare_pion_component(WireLabel(1, 'up', True, 3), WireLabel(1, 'up', False, 6),
                                    {(3, 6): 0.75j, (5, 2): -0.5 + 0.25j})
        down = prepare_pion_component(WireLabel(1, 'down', False, 7), WireLabel(1, 'down', True, 0),
                                      {(7, 0): -0.125j, (0, 3): 0j})
        pion = NeutralPionState(PionState((up, down)), (('line', 3), ('line', 7)), ('binding', 1j))
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        joint_record = object()
        starts = (joint_record, 'first port'), (joint_record, 'second port')
        for exchange, phase, fifo in product(combinations(range(3), 2), range(4), ((), (7, -4, 6))):
            with self.subTest(exchange=exchange, phase=phase, fifo=fifo):
                initial = pion, boundary, -17, fifo
                settings = {'scale': 5, 'colour_exchange': exchange, 'phase_quarters': phase}
                output = neutral_pion_two_photon_transition(*initial, refresh=43, photon_starts=starts, **settings)
                self.assertEqual(output.refresh, 43)
                for photon, start in zip((output.first_photon, output.second_photon), starts, strict=True):
                    self.assertEqual((photon.name, photon.charge), ('photon', 0))
                    self.assertIs(photon.start, start)
                self.assertEqual(output.parent_exit.constituents.components[0].quark, up.quark._replace(active=False))
                self.assertEqual(output.crossing.outgoing_record, 7 if fifo else 3)
                *restored, photons = undo_neutral_pion_two_photon_transition(output, **settings)
                self.assertEqual(tuple(restored), initial)
                self.assertEqual(photons, starts)
                self.assertEqual(neutral_pion_two_photon_transition(
                    *restored, refresh=43, photon_starts=photons, **settings,
                ), output)

    def test_two_photon_width_matches_lean_bounds(self) -> None:
        width = neutral_pion_two_photon_width() / ELECTRON_MASS_MEV
        self.assertTrue(1.52e-5 < width < 1.523e-5)
        self.assertTrue(6.56e4 < 1 / width < 6.58e4)

    def test_two_photon_timer_matches_the_width_with_refresh_rounding(self) -> None:
        rng = Random(2026)
        refresh_seconds = 1e-18
        samples = 100_000
        lifetime = 1000 * HBAR_GEV_SECONDS / neutral_pion_two_photon_width()
        hazard = refresh_seconds / lifetime
        success_probability = -expm1(-hazard)
        expected = refresh_seconds / success_probability
        standard_error = expected * sqrt(exp(-hazard) / samples)
        simulated = refresh_seconds * mean(
            sample_neutral_pion_two_photon_refresh(rng, refresh_seconds=refresh_seconds) for _ in range(samples)
        )
        self.assertLess(abs(simulated - expected), 5 * standard_error)

    def test_timed_two_photon_handoff_preserves_supplied_starts_and_reverses(self) -> None:
        up = prepare_pion_component(WireLabel(1, 'up', True, 3), WireLabel(1, 'up', False, 6), {(3, 6): 0.75j})
        down = prepare_pion_component(WireLabel(1, 'down', False, 7), WireLabel(1, 'down', True, 0), {(7, 0): -0.125j})
        pion = NeutralPionState(PionState((up, down)), (('line', 3), ('line', 7)), ('binding', 1j))
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        initial = pion, boundary, -17, (7, -4, 6)
        route = {'scale': 5, 'colour_exchange': (0, 2), 'phase_quarters': 3}
        refresh_seconds = 1e-18
        starts = object(), object()
        emitted_refreshes = set()
        for seed in (0, 3, 17):
            with self.subTest(seed=seed):
                rng, reference = Random(seed), Random(seed)
                refresh = sample_neutral_pion_two_photon_refresh(reference, refresh_seconds=refresh_seconds)
                timed = sample_timed_neutral_pion_two_photon_transition(
                    *initial, rng=rng, refresh_seconds=refresh_seconds, photon_starts=starts, **route,
                )
                emitted_refreshes.add(timed.refresh)
                self.assertEqual(timed.refresh, refresh)
                self.assertEqual(timed, neutral_pion_two_photon_transition(
                    *initial, refresh=refresh, photon_starts=starts, **route,
                ))
                self.assertEqual(rng.getstate(), reference.getstate())
                self.assertEqual(undo_neutral_pion_two_photon_transition(timed, **route), (*initial, starts))
        self.assertGreater(len(emitted_refreshes), 1)

    def test_competing_timer_samples_the_summed_width_and_relative_branching(self) -> None:
        self.assertEqual(neutral_pion_branching_fractions(), (1, 0, 0, 0))
        rng = Random(0)
        self.assertEqual(sample_neutral_pion_decay_selection(rng, refresh_seconds=1e-18).channel, 'two_photon')
        with self.assertRaisesRegex(ValueError, 'finite and nonnegative'):
            neutral_pion_branching_fractions(-1)
        with self.assertRaisesRegex(ValueError, 'finite and nonnegative'):
            neutral_pion_branching_fractions(dalitz_to_two_photon_ratio=-1)
        with self.assertRaisesRegex(ValueError, 'two-electron threshold'):
            sample_neutral_pion_decay_selection(Random(0), refresh_seconds=1e-18, mass_mev=ELECTRON_MASS_MEV,
                                                electron_pair_to_two_photon_ratio=0.5)
        with self.assertRaisesRegex(ValueError, 'four-electron threshold'):
            sample_neutral_pion_decay_selection(Random(0), refresh_seconds=1e-18, mass_mev=3 * ELECTRON_MASS_MEV,
                                                double_dalitz_to_two_photon_ratio=0.5)

        # Raise the rare widths to test all four frequencies in a small run.
        rng, clock_rng = Random(2026), Random(2026)
        dt, trials = 1e-18, 20_000
        rate = neutral_pion_two_photon_width() * 2.5 / (1000 * HBAR_GEV_SECONDS)
        samples = {'electron_positron': [], 'dalitz': [], 'double_dalitz': [], 'two_photon': []}
        for _ in range(trials):
            entry = sample_neutral_pion_decay_selection(rng, refresh_seconds=dt,
                                                       electron_pair_to_two_photon_ratio=0.5,
                                                       dalitz_to_two_photon_ratio=0.5,
                                                       double_dalitz_to_two_photon_ratio=0.5)
            self.assertEqual(entry.refresh, sample_decay_refresh(clock_rng, rate_per_second=rate, refresh_seconds=dt))
            clock_rng.random()
            samples[entry.channel].append(entry.refresh)
        for channel in samples:
            fraction = 0.4 if channel == 'two_photon' else 0.2
            self.assertAlmostEqual(len(samples[channel]) / trials, fraction, delta=0.015)
            self.assertAlmostEqual(mean(samples[channel]), mean(samples['two_photon']), delta=4)

    def test_shared_timer_routes_all_enabled_branches_and_reverses(self) -> None:
        up = prepare_pion_component(WireLabel(1, 'up', True, 3), WireLabel(1, 'up', False, 6), {(3, 6): 0.75j})
        down = prepare_pion_component(WireLabel(1, 'down', False, 7), WireLabel(1, 'down', True, 0), {(7, 0): -0.125j})
        pion = NeutralPionState(PionState((up, down)), (3, 7), ('binding', 1j))
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        initial = pion, boundary, -17, (7, -4, 6)
        route = {'scale': 5, 'colour_exchange': (0, 2), 'phase_quarters': 3}
        test_widths = {'electron_pair_to_two_photon_ratio': 0.25, 'dalitz_to_two_photon_ratio': 0.25,
                    'double_dalitz_to_two_photon_ratio': 0.25}
        fractions = neutral_pion_branching_fractions(**test_widths)
        pair_limit = fractions.electron_positron
        double_dalitz_limit = pair_limit + fractions.double_dalitz
        dalitz_limit = double_dalitz_limit + fractions.dalitz
        refreshes = set()
        photons = ('photon A', 'photon B')
        dalitz = DalitzStarts(tuple(object() for _ in range(3)), tuple(object() for _ in range(4)))
        for branch_draw, expected_type in ((pair_limit / 2, NeutralPionTransition),
                                           (pair_limit, NeutralPionDoubleDalitzTransition),
                                           (double_dalitz_limit, NeutralPionDalitzTransition),
                                           (dalitz_limit, NeutralPionTwoPhotonTransition)):
            rng = Random(2026)
            with patch.object(rng, 'random', side_effect=(0.4, branch_draw)):
                decay = sample_timed_neutral_pion_decay(
                    *initial, rng=rng, refresh_seconds=1e-18, electron_start=('e-', 2),
                    positron_start=('e+', 5), photon_starts=photons, dalitz_starts=dalitz, **test_widths, **route,
                )
            self.assertIsInstance(decay, expected_type)
            refreshes.add(decay.refresh)
            if isinstance(decay, NeutralPionTransition):
                self.assertEqual(decay.electron, PionProduct('electron', -1, ('e-', 2)))
                self.assertEqual(decay.positron, PionProduct('positron', 1, ('e+', 5)))
            elif isinstance(decay, NeutralPionTwoPhotonTransition):
                self.assertEqual(decay, neutral_pion_two_photon_transition(
                    *initial, refresh=decay.refresh, photon_starts=photons, **route,
                ))
                self.assertEqual(undo_neutral_pion_two_photon_transition(decay, **route), (*initial, photons))
            elif isinstance(decay, NeutralPionDalitzTransition):
                self.assertEqual((decay.electron.charge, decay.positron.charge, decay.photon.charge), (-1, 1, 0))
                self.assertEqual(decay, neutral_pion_dalitz_transition(
                    *initial, refresh=decay.refresh, daughter_starts=dalitz.single, **route,
                ))
                self.assertEqual(undo_neutral_pion_dalitz_transition(decay, **route), (*initial, dalitz.single))
                for product, start in zip((decay.electron, decay.positron, decay.photon), dalitz.single, strict=True):
                    self.assertIs(product.start, start)
            else:
                products = decay.first_electron, decay.first_positron, decay.second_electron, decay.second_positron
                self.assertEqual([(item.name, item.charge) for item in products],
                                 [('electron', -1), ('positron', 1), ('electron', -1), ('positron', 1)])
                self.assertEqual(decay, neutral_pion_double_dalitz_transition(
                    *initial, refresh=decay.refresh, daughter_starts=dalitz.double, **route,
                ))
                self.assertEqual(undo_neutral_pion_dalitz_transition(decay, **route), (*initial, dalitz.double))
                for product, start in zip(products, dalitz.double, strict=True):
                    self.assertIs(product.start, start)
            self.assertEqual(undo_neutral_pion_transition(decay, **route), initial)
        self.assertEqual(len(refreshes), 1)

        # An explicit test ratio enables a branch only with supplied starts.
        for ratio in ('dalitz_to_two_photon_ratio', 'double_dalitz_to_two_photon_ratio'):
            rng = Random(2026)
            with self.assertRaisesRegex(ValueError, 'daughter starts'):
                sample_timed_neutral_pion_decay(
                    *initial, rng=rng, refresh_seconds=1e-18, electron_start='e-', positron_start='e+',
                    photon_starts=photons, **{ratio: 0.25}, **route,
                )
            self.assertEqual(rng.getstate(), Random(2026).getstate())

    def test_neutral_handoff_restores_both_flavour_components_and_parent_records(self) -> None:
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        lines = (('quark line', 3), ('antiquark line', 7))
        binding = ('coherent binding', (1j, -0.125 + 0.25j))
        for active, exchange, quarters, fifo in product(
            (False, True), combinations(range(3), 2), range(4), ((), (7, -4, 6)),
        ):
            with self.subTest(active=active, exchange=exchange, quarters=quarters, fifo=fifo):
                up = prepare_pion_component(WireLabel(1, 'up', active, 3), WireLabel(1, 'up', not active, 6),
                                            {(3, 6): 0.75j, (5, 2): -0.5 + 0.25j})
                down = prepare_pion_component(WireLabel(1, 'down', not active, 7), WireLabel(1, 'down', active, 0),
                                              {(7, 0): -0.125j, (0, 3): 0j})
                pion = NeutralPionState(PionState((up, down)), lines, binding)
                settings = {'scale': 5, 'colour_exchange': exchange, 'phase_quarters': quarters}
                output = neutral_pion_transition(
                    pion, boundary, -17, fifo, refresh=43, electron_start=('e-', 2), positron_start=('e+', 5),
                    **settings,
                )
                self.assertEqual(output.refresh, 43)
                self.assertEqual(output.electron, PionProduct('electron', -1, ('e-', 2)))
                self.assertEqual(output.positron, PionProduct('positron', 1, ('e+', 5)))
                self.assertEqual(output.electron.charge + output.positron.charge, pion.constituents.charge)
                self.assertEqual((output.parent_exit.lines, output.parent_exit.binding), (lines, binding))
                for original, routed in zip(pion.constituents.components, output.parent_exit.constituents.components,
                                            strict=True):
                    self.assertEqual(routed.quark, original.quark._replace(active=not original.quark.active))
                    self.assertEqual(routed.antiquark, original.antiquark._replace(active=not original.antiquark.active))
                    self.assertEqual(routed.amplitudes, original.amplitudes)
                self.assertEqual(output.crossing.amplitudes, {0: boundary[1], 1: boundary[0]})
                self.assertEqual(output.crossing.outgoing_record, 7 if fifo else 3)
                self.assertEqual(undo_neutral_pion_transition(output, **settings), (pion, boundary, -17, fifo))

    def test_requires_the_two_lean_parent_lines(self) -> None:
        pion = NeutralPionState(PionState(()), ('one line',), 'binding')
        with self.assertRaisesRegex(ValueError, 'two parent line records'):
            neutral_pion_transition(
                pion, {0: {}, 1: {}}, 0, (), refresh=0, electron_start=(), positron_start=(),
                scale=1, colour_exchange=(0, 1),
            )


class ChargedPionTransitionTests(TestCase):
    def test_charged_pion_lifetime_and_electron_to_muon_ratio(self) -> None:
        rates = CHARGED_PION_RATES
        self.assertTrue(2.61592e-8 < 1 / rates.muon_per_second < 2.61602e-8)
        self.assertTrue(1.32e-4 < rates.electron_to_muon_ratio < 1.34e-4)
        samples = 1_000_000
        refresh_seconds = 1e-10
        rng = Random(2026)
        electrons = total_refreshes = 0
        for _ in range(samples):
            selection = sample_charged_pion_decay_selection(rng, refresh_seconds=refresh_seconds)
            electrons += selection.channel == 'electron'
            total_refreshes += selection.refresh
        hazard = refresh_seconds * rates.total_per_second
        expected_mean = refresh_seconds / -expm1(-hazard)
        mean_error = expected_mean * sqrt(exp(-hazard) / samples)
        self.assertAlmostEqual(total_refreshes * refresh_seconds / samples, expected_mean, delta=5 * mean_error)
        p = rates.electron_per_second / rates.total_per_second
        observed_ratio = electrons / (samples - electrons)
        ratio_error = sqrt(p / (samples * (1 - p)**3))
        self.assertGreater(electrons, 0)
        self.assertAlmostEqual(observed_ratio, rates.electron_to_muon_ratio, delta=5 * ratio_error)

    def test_shared_charged_pion_clock_routes_and_inverts_both_channels(self) -> None:
        up = WireLabel(1, 'up', True, 3)
        antidown = WireLabel(1, 'down', False, 6)
        component = prepare_pion_component(up, antidown, {(1, 6): 0.75j, (5, 2): -0.5 + 0.25j})
        pion = ChargedPionState(component, ('binding line', (1 - 2j, 0.125j)))
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        rng = Random(2026)
        route = {'scale': 5, 'colour_exchange': (0, 2), 'phase_quarters': 3}
        rates = CHARGED_PION_RATES
        p = rates.electron_per_second / rates.total_per_second
        expected_clock = Random()
        with patch.object(expected_clock, 'random', return_value=0.4):
            expected_refresh = sample_decay_refresh(expected_clock, rate_per_second=rates.total_per_second,
                                                    refresh_seconds=1e-10)
        for mark, expected_type in ((p / 2, ChargedPionTransition), (p, ChargedPionMuonTransition)):
            with self.subTest(expected_type=expected_type.__name__):
                with patch.object(rng, 'random', side_effect=(0.4, mark)):
                    result = sample_timed_charged_pion_decay(
                        pion, boundary, -17, (7, -4, 6), rng=rng, refresh_seconds=1e-10,
                        positron_start=('e+', 2), electron_neutrino_start=('nu_e', 5),
                        positive_muon_start=('mu+', 3), muon_neutrino_start=('nu_mu', 7), **route,
                    )
                self.assertIsInstance(result, expected_type)
                self.assertEqual(result.refresh, expected_refresh)
                if isinstance(result, ChargedPionMuonTransition):
                    self.assertEqual(result.positive_muon, PionProduct('positive muon', 1, ('mu+', 3)))
                    self.assertEqual(result.muon_neutrino, PionProduct('muon neutrino', 0, ('nu_mu', 7)))
                else:
                    self.assertEqual(result.positron, PionProduct('positron', 1, ('e+', 2)))
                    self.assertEqual(result.electron_neutrino, PionProduct('electron neutrino', 0, ('nu_e', 5)))
                self.assertEqual(undo_charged_pion_transition(result, **route), (pion, boundary, -17, (7, -4, 6)))

    def test_charged_pion_handoff_restores_the_full_parent_and_boundary(self) -> None:
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        for active, exchange, quarters, fifo in product(
            (False, True), combinations(range(3), 2), range(4), ((), (7, -4, 6)),
        ):
            with self.subTest(active=active, exchange=exchange, quarters=quarters, fifo=fifo):
                up = WireLabel(1, 'up', active, 3)
                antidown = WireLabel(1, 'down', not active, 6)
                component = prepare_pion_component(up, antidown, {(1, 6): 0.75j, (5, 2): -0.5 + 0.25j})
                pion = ChargedPionState(component, ('binding line', (1 - 2j, 0.125j)))
                output = charged_pion_transition(
                    pion, boundary, -17, fifo, refresh=43, positron_start=('p+', 2), electron_neutrino_start=('nu_e', 5),
                    scale=5, colour_exchange=exchange, phase_quarters=quarters,
                )
                self.assertEqual(output.refresh, 43)
                self.assertEqual(output.positron, PionProduct('positron', 1, ('p+', 2)))
                self.assertEqual(output.electron_neutrino, PionProduct('electron neutrino', 0, ('nu_e', 5)))
                self.assertEqual(output.parent_exit.binding, pion.binding)
                routed = output.parent_exit.constituents
                self.assertEqual(routed.quark, up._replace(active=not active))
                self.assertEqual(routed.antiquark, antidown._replace(active=active))
                self.assertEqual(routed.amplitudes, component.amplitudes)
                self.assertEqual(len(routed.amplitudes), 6)
                self.assertEqual(output.crossing.amplitudes, {0: boundary[1], 1: boundary[0]})
                self.assertEqual(output.crossing.coarse_word, -4)
                self.assertEqual(output.crossing.outgoing_record, 7 if fifo else 3)
                self.assertEqual(output.crossing.records, (-4, 6, 3) if fifo else ())
                self.assertEqual(
                    undo_charged_pion_transition(output, scale=5, colour_exchange=exchange, phase_quarters=quarters),
                    (pion, boundary, -17, fifo),
                )

    def test_neutral_pair_cannot_enter_positive_pion_transition(self) -> None:
        component = prepare_pion_component(WireLabel(1, 'up', False, 3), WireLabel(1, 'up', True, 6),
                                           {(1, 6): 1})
        with self.assertRaisesRegex(ValueError, 'up and antidown'):
            charged_pion_transition(
                ChargedPionState(component, 'binding'), {0: {}, 1: {}}, 0, (),
                refresh=0, positron_start=(), electron_neutrino_start=(), scale=1, colour_exchange=(0, 1),
            )
