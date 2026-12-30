from collections import Counter
from itertools import chain, product
from math import exp, expm1, sqrt
from random import Random
from unittest import TestCase
from unittest.mock import patch

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS
from pmk_charged_kaon_route import prepare_charged_kaon
from pmk_charged_pion_timing import sample_charged_pion_decay_refresh
from pmk_kaon_decay import KAON_DECAY_RATES, KaonDaughterStarts, KaonPartialRates, sample_kaon_decay_selection, sample_timed_kaon_decay, undo_kaon_decay
from pmk_kaon_muon_chain import KaonMuonDecayChain
from pmk_kaon_semileptonic_chain import (
    KaonSemileptonicDecayChain, KaonSemileptonicMuonDecayChain,
)
from pmk_kaon_three_pion_chain import KaonMixedThreePionDecayChain, KaonThreePionDecayChain, PionLeptonStarts
from pmk_kaon_transition import BoundChargedKaon, ChargedKaonTransition
from pmk_kaon_two_pion_chain import KaonTwoPionDecayChain
from pmk_meson_loop import prepare_colour_pair
from pmk_muon_decay_timing import sample_decay_refresh, sample_muon_decay_refresh
from pmk_pion_route import PionState, prepare_pion_component
from pmk_pion_transition import ChargedPionState, NeutralPionState, sample_neutral_pion_decay_selection
from pmk_wire_schedule import WireLabel


class KaonDecayTests(TestCase):
    def test_branch_fractions_and_sum_of_rates(self) -> None:
        rates = KAON_DECAY_RATES
        fractions = rates.branching_fractions()
        self.assertAlmostEqual(sum(fractions.values()), 1)
        self.assertEqual({channel for channel, fraction in fractions.items() if fraction},
                         {'muon', 'semileptonic_electron', 'semileptonic_muon'})
        self.assertEqual(fractions['semileptonic_muon'], fractions['semileptonic_electron'])
        self.assertAlmostEqual(rates.partial_lifetime_seconds * 1e9, 17.386, places=3)
        rng = Random(2026)
        samples, dt = 1_000_000, 1e-10
        counts = Counter()
        total_refreshes = 0
        for _ in range(samples):
            refresh, channel = sample_kaon_decay_selection(rng, refresh_seconds=dt)
            counts[channel] += 1
            total_refreshes += refresh
        for channel, probability in fractions.items():
            self.assertAlmostEqual(counts[channel] / samples, probability,
                                   delta=5 * sqrt(probability * (1 - probability) / samples))
        hazard = rates.total_per_second * dt
        expected_mean = dt / -expm1(-hazard)
        self.assertAlmostEqual(total_refreshes * dt / samples, expected_mean,
                               delta=5 * expected_mean * sqrt(exp(-hazard) / samples))

    def test_zero_rates_disable_exits(self) -> None:
        rates = KaonPartialRates(0, 0, 0, 0, 3, 0)
        self.assertEqual(sample_kaon_decay_selection(Random(0), refresh_seconds=0.1, rates=rates).channel, 'two_pion')
        for rates in (KaonPartialRates(0, 0, 0, 0, 0, 0), KaonPartialRates(-1, 0, 0, 0, 3, 0)):
            with self.assertRaisesRegex(ValueError, 'partial rates'):
                sample_kaon_decay_selection(Random(0), refresh_seconds=0.1, rates=rates)

    def test_each_selected_chain_starts_at_the_shared_refresh_and_reverses(self) -> None:
        pion_up = WireLabel(1, 'up', True, 3)
        pion_down = WireLabel(1, 'down', True, 4)
        pion_amplitudes = {(1, 6): 0.75j, (3, 2): 0.125 - 0.5j}
        positive = ChargedPionState(prepare_pion_component(pion_up, WireLabel(1, 'down', False, 6), pion_amplitudes), 'positive')
        negative = ChargedPionState(prepare_pion_component(pion_down, WireLabel(1, 'up', False, 5), pion_amplitudes), 'negative')
        neutral_component = prepare_pion_component(pion_up, WireLabel(1, 'up', False, 6), pion_amplitudes)
        neutral = NeutralPionState(PionState((neutral_component,)), (3, 7), 'neutral')
        starts = KaonDaughterStarts(
            'prompt e+', 'prompt nu_e', (0.5 + 0.25j, -0.5j), 'prompt nu_mu', neutral,
            (positive, positive._replace(binding='second positive')), negative,
            tuple(PionLeptonStarts(*(f'{i}:{label}' for label in ('electron', 'nu_e', 'muon', 'nu_mu'))) for i in range(3)),
            'pion e-', 'pion e+', ('A1', 'A2'), ('B1', 'B2'), neutral._replace(lines=(5, 2), binding='second neutral'),
        )
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        retained = prepare_colour_pair({(2, 5): 0.125 - 0.5j, (3, 2): 0j})
        settings = dict(kaon_scale=5, pion_scale=7, muon_scale=11, colour_exchange=(0, 2), phase_quarters=3)
        dt = 1e-18
        types = (ChargedKaonTransition, KaonMuonDecayChain, KaonSemileptonicDecayChain,
                 KaonSemileptonicMuonDecayChain, KaonTwoPionDecayChain, KaonThreePionDecayChain, KaonMixedThreePionDecayChain)
        for active, fifo, slot in product((False, True), ((), (7, -4, 6)), range(len(types))):
            with self.subTest(active=active, fifo=fifo, channel=types[slot].__name__):
                up, antistrange = WireLabel(1, 'up', active, 3), WireLabel(0, 'down', not active, 6)
                state = prepare_charged_kaon(up, antistrange, pion_amplitudes)
                kaon = BoundChargedKaon(state._replace(retained=retained), tuple(range(7)), ('kaon binding', 0.5j))
                rates = KaonPartialRates(1, 2, 3, 4, 5, 6, 7)
                mark = (sum(rates[:slot]) + rates[slot] / 2) / rates.total_per_second
                rng = Random(2026)
                draws = chain((0.4, mark), iter(rng.random, None))
                with patch.object(rng, 'random', side_effect=draws):
                    decay = sample_timed_kaon_decay(
                        kaon, boundary, -17, fifo, rng=rng, refresh_seconds=dt, starts=starts, rates=rates, **settings,
                    )
                expected = Random(2026)
                with patch.object(expected, 'random', return_value=0.4):
                    refresh = sample_decay_refresh(expected, rate_per_second=rates.total_per_second, refresh_seconds=dt)
                self.assertIsInstance(decay, types[slot])
                if isinstance(decay, ChargedKaonTransition):
                    self.assertEqual(decay.refresh, refresh)
                    self.assertEqual(decay.positron.start, starts.prompt_positron)
                else:
                    self.assertEqual(decay.kaon_refresh, refresh)
                    if isinstance(decay, KaonMuonDecayChain):
                        wait = sample_muon_decay_refresh(expected, refresh_seconds=dt)
                        self.assertEqual(decay.muon_wait_refreshes, wait)
                    elif isinstance(decay, (KaonSemileptonicDecayChain, KaonSemileptonicMuonDecayChain)):
                        wait = sample_neutral_pion_decay_selection(expected, refresh_seconds=dt).refresh
                        self.assertEqual(decay.pion_decay.refresh, wait)
                    else:
                        first = decay.first_positive_decay if isinstance(decay, KaonThreePionDecayChain) else decay.charged_decay
                        wait = sample_charged_pion_decay_refresh(expected, refresh_seconds=dt)
                        self.assertEqual(first.refresh, wait)

                restored, packet, word, old_fifo, *daughter_starts = undo_kaon_decay(decay, **settings)
                self.assertEqual((packet, word, old_fifo), (boundary, -17, fifo))
                self.assertEqual((restored.lines, restored.binding), (kaon.lines, kaon.binding))
                self.assertEqual((restored.constituents.up, restored.constituents.antistrange), (up, antistrange))
                expected_starts = (
                    [], [starts.prompt_positive_muon, starts.prompt_muon_neutrino],
                    [neutral, starts.prompt_positron, starts.prompt_electron_neutrino],
                    [neutral, starts.prompt_positive_muon, starts.prompt_muon_neutrino],
                    [starts.positive_pions[0], neutral], [starts.positive_pions, negative],
                    [starts.positive_pions[0], (neutral, starts.second_neutral_pion)],
                )
                self.assertEqual(daughter_starts, expected_starts[slot])
                if not active:
                    self.assertEqual(restored, kaon)
                for before, after in ((state.amplitudes, restored.constituents.amplitudes),
                                      (retained, restored.constituents.retained)):
                    self.assertEqual(before.keys(), after.keys())
                    for mode in before:
                        self.assertAlmostEqual(before[mode], after[mode], places=14)
