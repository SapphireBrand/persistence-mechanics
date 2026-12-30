from itertools import chain, product
from math import exp, expm1, sqrt
from random import Random
from unittest import TestCase
from unittest.mock import patch

import numpy as np

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS
from pmk_charged_kaon_route import prepare_charged_kaon
from pmk_kaon_semileptonic_chain import (
    KAON_ELECTRON_L3_RATE_PER_SECOND, KAON_L3_PHASE_SPACE, KAON_MUON_L3_RATE_PER_SECOND,
    sample_kaon_electron_l3_refresh, sample_kaon_muon_l3_refresh,
    sample_timed_kaon_semileptonic_chain, sample_timed_kaon_semileptonic_muon_chain,
    undo_kaon_semileptonic_chain, undo_kaon_semileptonic_muon_chain,
)
from pmk_kaon_transition import BoundChargedKaon
from pmk_meson_loop import prepare_colour_pair
from pmk_muon_decay import ELECTRON_MASS_MEV
from pmk_muon_decay_timing import HBAR_GEV_SECONDS, sample_timed_positive_muon_decay_event
from pmk_pion_route import PionState, prepare_pion_component
from pmk_pion_transition import (
    DalitzStarts,
    NEUTRAL_PION_MASS_MEV, NeutralPionDalitzTransition, NeutralPionDoubleDalitzTransition,
    NeutralPionState, NeutralPionTransition, NeutralPionTwoPhotonTransition, neutral_pion_branching_fractions,
    neutral_pion_two_photon_width, sample_neutral_pion_decay_selection, sample_timed_neutral_pion_decay,
)
from pmk_wire_schedule import WireLabel


class KaonSemileptonicChainTests(TestCase):
    def test_muonic_channel_runs_both_clocks_and_reassembles_the_full_kaon(self) -> None:
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        retained = prepare_colour_pair({(2, 5): 0.125 - 0.5j, (3, 2): 0j, (1, 4): 0.25j})
        pion_up = prepare_pion_component(WireLabel(1, 'up', True, 3), WireLabel(1, 'up', False, 6), {(3, 6): 0.75j})
        pion_down = prepare_pion_component(WireLabel(1, 'down', False, 7), WireLabel(1, 'down', True, 0), {(7, 0): -0.125j})
        pion = NeutralPionState(PionState((pion_up, pion_down)), (3, 7), ('pion binding', 1j))
        spinor, prompt = (0.6 + 0.2j, -0.1j), ('nu_mu', 7)
        settings = {'kaon_scale': 5, 'pion_scale': 7, 'muon_scale': 11, 'colour_exchange': (0, 2), 'phase_quarters': 3}
        dalitz = DalitzStarts(('e-', 'e+', 'gamma'), ('e1-', 'e1+', 'e2-', 'e2+'))
        test_widths = {'electron_pair_to_two_photon_ratio': 0.25, 'dalitz_to_two_photon_ratio': 0.25,
                    'double_dalitz_to_two_photon_ratio': 0.25}
        def select_daughter(rng, **options):
            return sample_neutral_pion_decay_selection(rng, **(options | test_widths))

        self.enterContext(patch('pmk_pion_transition.sample_neutral_pion_decay_selection', side_effect=select_daughter))
        fractions = neutral_pion_branching_fractions(**test_widths)
        pair_limit = fractions.electron_positron
        double_limit = pair_limit + fractions.double_dalitz
        exits = ((pair_limit / 2, NeutralPionTransition), (pair_limit, NeutralPionDoubleDalitzTransition),
                 (double_limit, NeutralPionDalitzTransition), (double_limit + fractions.dalitz, NeutralPionTwoPhotonTransition))
        observed_orders = set()
        for active, fifo, (mark, expected_type) in product((False, True), ((), (7, -4, 6)), exits):
            with self.subTest(active=active, fifo=fifo, channel=expected_type.__name__):
                up, antistrange = WireLabel(1, 'up', active, 3), WireLabel(0, 'down', not active, 6)
                state = prepare_charged_kaon(up, antistrange, {(2, 5): 0.75j, (5, 2): -0.5 + 0.25j, (7, 0): 0j})
                kaon = BoundChargedKaon(state._replace(retained=retained), tuple(range(7)), ('kaon binding', 0.5j))
                dt = 1e-18
                # Force the muon to finish first for the static two-photon case.
                prefix = (0.6, mark, 0.0) if not active and expected_type is NeutralPionTwoPhotonTransition else (0.6, mark)
                rng = Random(2026)
                with patch.object(rng, 'random', side_effect=chain((0.4,), prefix, iter(rng.random, None))):
                    event = sample_timed_kaon_semileptonic_muon_chain(
                        kaon, boundary, -17, fifo, rng=rng, refresh_seconds=dt, neutral_pion_start=pion,
                        positive_muon_spinor=spinor, muon_neutrino_start=prompt,
                        pion_electron_start=('daughter e-', 3), pion_positron_start=('daughter e+', 7),
                        pion_photon_starts=('first photon', 'second photon'), pion_dalitz_starts=dalitz, **settings,
                    )
                expected_rng = Random(2026)
                with patch.object(expected_rng, 'random', side_effect=chain((0.4,), prefix, iter(expected_rng.random, None))):
                    kaon_refresh = sample_kaon_muon_l3_refresh(expected_rng, refresh_seconds=dt)
                    expected_pion = sample_timed_neutral_pion_decay(
                        pion, {0: boundary[1], 1: boundary[0]}, 0, (), rng=expected_rng, refresh_seconds=dt,
                        electron_start=('daughter e-', 3), positron_start=('daughter e+', 7),
                        photon_starts=('first photon', 'second photon'), dalitz_starts=dalitz, scale=7, colour_exchange=(0, 2), phase_quarters=3,
                    )
                    expected_muon = sample_timed_positive_muon_decay_event(
                        spinor, -4, (-4, 6, 3) if fifo else (), rng=expected_rng, scale=11, refresh_seconds=dt,
                    )
                self.assertEqual(event.kaon_refresh, kaon_refresh)
                self.assertEqual(event.prompt_neutrino, ('muon neutrino', 0, prompt))
                self.assertIsInstance(event.pion_decay, expected_type)
                self.assertEqual((event.pion_decay, event.muon_decay), (expected_pion, expected_muon))
                self.assertEqual(event.pion_refresh, kaon_refresh + expected_pion.refresh)
                self.assertEqual(event.muon_refresh, kaon_refresh + expected_muon.refresh)
                observed_orders.add(event.pion_refresh < event.muon_refresh)
                restored, *rest = undo_kaon_semileptonic_muon_chain(event, **settings)
                self.assertEqual(rest, [boundary, -17, fifo, pion, spinor, prompt])
                self.assertEqual((restored.lines, restored.binding), (kaon.lines, kaon.binding))
                self.assertEqual((restored.constituents.up, restored.constituents.antistrange), (up, antistrange))
                if not active:
                    self.assertEqual(restored, kaon)
                for original, recovered in ((state.amplitudes, restored.constituents.amplitudes),
                                            (retained, restored.constituents.retained)):
                    self.assertEqual(original.keys(), recovered.keys())
                    for mode in original:
                        self.assertAlmostEqual(original[mode], recovered[mode], places=14)
        self.assertEqual(observed_orders, {False, True})

    def test_leading_order_integral_and_chain_times(self) -> None:
        z = (NEUTRAL_PION_MASS_MEV / (966.5 * ELECTRON_MASS_MEV))**2
        q2 = np.linspace(0, (1 - sqrt(z))**2, 20_001)
        integrated = np.trapezoid(np.maximum(0, (1 + z - q2)**2 - 4 * z)**1.5, q2)
        self.assertAlmostEqual(integrated, KAON_L3_PHASE_SPACE, places=9)
        self.assertAlmostEqual(KAON_ELECTRON_L3_RATE_PER_SECOND / 1e6, 3.720703893, places=8)
        self.assertEqual(KAON_MUON_L3_RATE_PER_SECOND, KAON_ELECTRON_L3_RATE_PER_SECOND)
        dt, samples = 1e-18, 250_000
        rng = Random(2026)
        kaon = pion = 0
        for _ in range(samples):
            kaon += sample_kaon_electron_l3_refresh(rng, refresh_seconds=dt)
            pion += sample_neutral_pion_decay_selection(rng, refresh_seconds=dt).refresh
        pion_rate = neutral_pion_two_photon_width() / (1000 * HBAR_GEV_SECONDS * neutral_pion_branching_fractions().two_photon)
        for total, rate in ((kaon, KAON_ELECTRON_L3_RATE_PER_SECOND), (pion, pion_rate)):
            hazard = dt * rate
            expected = dt / -expm1(-hazard)
            error = expected * sqrt(exp(-hazard) / samples)
            self.assertAlmostEqual(dt * total / samples, expected, delta=5 * error)

    def test_all_pion_exits_restore_the_full_kaon_and_boundary(self) -> None:
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        retained = prepare_colour_pair({(2, 5): 0.125 - 0.5j, (3, 2): 0j, (1, 4): 0.25j})
        up = prepare_pion_component(WireLabel(1, 'up', True, 3), WireLabel(1, 'up', False, 6), {(3, 6): 0.75j})
        down = prepare_pion_component(WireLabel(1, 'down', False, 7), WireLabel(1, 'down', True, 0), {(7, 0): -0.125j})
        pion = NeutralPionState(PionState((up, down)), (3, 7), ('pion binding', 1j))
        settings = {'kaon_scale': 5, 'pion_scale': 7, 'colour_exchange': (0, 2), 'phase_quarters': 3}
        dalitz = DalitzStarts(('e-', 'e+', 'gamma'), ('e1-', 'e1+', 'e2-', 'e2+'))
        test_widths = {'electron_pair_to_two_photon_ratio': 0.25, 'dalitz_to_two_photon_ratio': 0.25,
                    'double_dalitz_to_two_photon_ratio': 0.25}
        def select_daughter(rng, **options):
            return sample_neutral_pion_decay_selection(rng, **(options | test_widths))

        self.enterContext(patch('pmk_pion_transition.sample_neutral_pion_decay_selection', side_effect=select_daughter))
        fractions = neutral_pion_branching_fractions(**test_widths)
        pair_limit = fractions.electron_positron
        double_limit = pair_limit + fractions.double_dalitz
        exits = ((pair_limit / 2, NeutralPionTransition), (pair_limit, NeutralPionDoubleDalitzTransition),
                 (double_limit, NeutralPionDalitzTransition), (double_limit + fractions.dalitz, NeutralPionTwoPhotonTransition))
        for active, fifo, (mark, expected_type) in product((False, True), ((), (7, -4, 6)), exits):
            with self.subTest(active=active, fifo=fifo, channel=expected_type.__name__):
                up, antistrange = WireLabel(1, 'up', active, 3), WireLabel(0, 'down', not active, 6)
                state = prepare_charged_kaon(up, antistrange, {(2, 5): 0.75j, (5, 2): -0.5 + 0.25j, (7, 0): 0j})
                kaon = BoundChargedKaon(state._replace(retained=retained), tuple(range(7)), ('kaon binding', 0.5j))
                rng = Random(2026)
                draws = chain((0.4, 0.6, mark), iter(rng.random, None))
                with patch.object(rng, 'random', side_effect=draws):
                    event = sample_timed_kaon_semileptonic_chain(
                        kaon, boundary, -17, fifo, rng=rng, refresh_seconds=1e-18, neutral_pion_start=pion,
                        positron_start=('e+', 2), electron_neutrino_start=('nu_e', 5),
                        pion_electron_start=('daughter e-', 3), pion_positron_start=('daughter e+', 7),
                        pion_photon_starts=('first photon', 'second photon'), pion_dalitz_starts=dalitz, **settings,
                    )
                self.assertIsInstance(event.pion_decay, expected_type)
                self.assertEqual(event.prompt_positron, ('positron', 1, ('e+', 2)))
                self.assertEqual(event.prompt_neutrino, ('electron neutrino', 0, ('nu_e', 5)))
                self.assertGreater(event.pion_refresh, event.kaon_refresh)
                expected_rng = Random(2026)
                with patch.object(expected_rng, 'random', side_effect=chain((0.6, mark), iter(expected_rng.random, None))):
                    expected_pion = sample_timed_neutral_pion_decay(
                        pion, {0: boundary[1], 1: boundary[0]}, -4, (-4, 6, 3) if fifo else (),
                        rng=expected_rng, refresh_seconds=1e-18,
                        electron_start=('daughter e-', 3), positron_start=('daughter e+', 7),
                        photon_starts=('first photon', 'second photon'), dalitz_starts=dalitz, scale=7, colour_exchange=(0, 2), phase_quarters=3,
                    )
                self.assertEqual(event.pion_decay, expected_pion)
                restored, *rest = undo_kaon_semileptonic_chain(event, **settings)
                self.assertEqual(rest, [boundary, -17, fifo, pion, ('e+', 2), ('nu_e', 5)])
                self.assertEqual((restored.lines, restored.binding), (kaon.lines, kaon.binding))
                self.assertEqual((restored.constituents.up, restored.constituents.antistrange), (up, antistrange))
                if not active:
                    self.assertEqual(restored, kaon)
                for original, recovered in ((state.amplitudes, restored.constituents.amplitudes),
                                            (retained, restored.constituents.retained)):
                    self.assertEqual(original.keys(), recovered.keys())
                    for mode in original:
                        self.assertAlmostEqual(original[mode], recovered[mode], places=14)
