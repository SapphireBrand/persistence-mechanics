from itertools import chain, product
from random import Random
from unittest import TestCase
from unittest.mock import patch

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS
from pmk_charged_kaon_route import prepare_charged_kaon
from pmk_kaon_transition import BoundChargedKaon
from pmk_kaon_two_pion_chain import (
    sample_kaon_two_pion_refresh, sample_timed_kaon_two_pion_chain,
    undo_kaon_two_pion_chain,
)
from pmk_meson_loop import prepare_colour_pair
from pmk_pion_route import PionState, prepare_pion_component
from pmk_pion_transition import (
    DalitzStarts,
    ChargedPionMuonTransition, ChargedPionState, ChargedPionTransition, NeutralPionDalitzTransition,
    NeutralPionDoubleDalitzTransition, NeutralPionState, NeutralPionTransition, NeutralPionTwoPhotonTransition,
    neutral_pion_branching_fractions, sample_neutral_pion_decay_selection, sample_timed_charged_pion_decay, sample_timed_neutral_pion_decay,
)
from pmk_wire_schedule import WireLabel


class KaonTwoPionChainTests(TestCase):
    def test_requires_a_supplied_width(self) -> None:
        rng = Random(0)
        with self.assertRaisesRegex(ValueError, 'no partial width'):
            sample_kaon_two_pion_refresh(rng, refresh_seconds=0.125)
        with patch.object(rng, 'random', return_value=0.5):
            self.assertEqual(sample_kaon_two_pion_refresh(rng, refresh_seconds=0.125, rate_per_second=2), 3)
        with self.assertRaisesRegex(ValueError, 'must be positive'):
            sample_kaon_two_pion_refresh(rng, refresh_seconds=0.125, rate_per_second=0)

    def test_all_daughter_exit_pairs_and_both_completion_orders_reverse(self) -> None:
        up = WireLabel(1, 'up', True, 3)
        charged = ChargedPionState(
            prepare_pion_component(up, WireLabel(1, 'down', False, 6), {(1, 6): 0.75j, (5, 2): -0.5 + 0.25j}),
            ('charged binding', 0.25j),
        )
        pion_up = prepare_pion_component(up, WireLabel(1, 'up', False, 6), {(3, 6): 0.75j})
        pion_down = prepare_pion_component(WireLabel(1, 'down', False, 7), WireLabel(1, 'down', True, 0), {(7, 0): -0.125j})
        neutral = NeutralPionState(PionState((pion_up, pion_down)), (3, 7), ('neutral binding', 1j))
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        retained = prepare_colour_pair({(2, 5): 0.125 - 0.5j, (3, 2): 0j, (1, 4): 0.25j})
        route = {'colour_exchange': (0, 2), 'phase_quarters': 3}
        scales = {'kaon_scale': 5, 'charged_pion_scale': 7, 'neutral_pion_scale': 11}
        charged_starts = dict(positron_start=('e+', 2), electron_neutrino_start=('nu_e', 5),
                              positive_muon_start=(0.5 + 0.25j, -0.5j), muon_neutrino_start=('nu_mu', 7))
        dalitz = DalitzStarts(('e-', 'e+', 'gamma'), ('e1-', 'e1+', 'e2-', 'e2+'))
        test_widths = {'electron_pair_to_two_photon_ratio': 0.25, 'dalitz_to_two_photon_ratio': 0.25,
                    'double_dalitz_to_two_photon_ratio': 0.25}
        def select_daughter(rng, **options):
            return sample_neutral_pion_decay_selection(rng, **(options | test_widths))

        self.enterContext(patch('pmk_pion_transition.sample_neutral_pion_decay_selection', side_effect=select_daughter))
        fractions = neutral_pion_branching_fractions(**test_widths)
        e_limit = fractions.electron_positron
        double_limit = e_limit + fractions.double_dalitz
        neutral_exits = ((e_limit / 2, NeutralPionTransition), (e_limit, NeutralPionDoubleDalitzTransition),
                         (double_limit, NeutralPionDalitzTransition),
                         (double_limit + fractions.dalitz, NeutralPionTwoPhotonTransition))
        charged_exits = ((0, ChargedPionTransition), (0.5, ChargedPionMuonTransition))
        observed_orders = set()
        for active, fifo, (charged_mark, charged_type), (neutral_mark, neutral_type) in product(
            (False, True), ((), (7, -4, 6)), charged_exits, neutral_exits,
        ):
            with self.subTest(active=active, fifo=fifo, charged=charged_type.__name__, neutral=neutral_type.__name__):
                wire, antistrange = WireLabel(1, 'up', active, 3), WireLabel(0, 'down', not active, 6)
                state = prepare_charged_kaon(wire, antistrange, {(2, 5): 0.75j, (5, 2): -0.5 + 0.25j, (7, 0): 0j})
                kaon = BoundChargedKaon(state._replace(retained=retained), tuple(range(7)), ('kaon binding', 0.5j))
                dt = 1e-18
                charged_wait = 0.6 if active else 0.0
                prefix = 0.4, charged_wait, charged_mark, 0.7, neutral_mark
                rng = Random(2026)
                with patch.object(rng, 'random', side_effect=chain(prefix, iter(rng.random, None))):
                    event = sample_timed_kaon_two_pion_chain(
                        kaon, boundary, -17, fifo, rng=rng, refresh_seconds=dt, rate_per_second=1e7,
                        charged_pion_start=charged, neutral_pion_start=neutral, **charged_starts,
                        neutral_electron_start=('neutral e-', 3),
                        neutral_positron_start=('neutral e+', 7), neutral_photon_starts=('photon A', 'photon B'), neutral_dalitz_starts=dalitz,
                        **route, **scales,
                    )
                replay = Random(2026)
                with patch.object(replay, 'random', side_effect=chain(prefix, iter(replay.random, None))):
                    refresh = sample_kaon_two_pion_refresh(replay, refresh_seconds=dt, rate_per_second=1e7)
                    expected_charged = sample_timed_charged_pion_decay(
                        charged, {0: {}, 1: {}}, -4, (-4, 6, 3) if fifo else (), rng=replay,
                        refresh_seconds=dt, scale=7, **charged_starts, **route,
                    )
                    expected_neutral = sample_timed_neutral_pion_decay(
                        neutral, {0: boundary[1], 1: boundary[0]}, 0, (), rng=replay, refresh_seconds=dt,
                        electron_start=('neutral e-', 3), positron_start=('neutral e+', 7),
                        photon_starts=('photon A', 'photon B'), dalitz_starts=dalitz, scale=11, **route,
                    )
                self.assertIsInstance(event.charged_decay, charged_type)
                self.assertIsInstance(event.neutral_decay, neutral_type)
                self.assertEqual((event.kaon_refresh, event.charged_decay, event.neutral_decay),
                                 (refresh, expected_charged, expected_neutral))
                self.assertEqual(event.charged_pion_refresh, refresh + expected_charged.refresh)
                self.assertEqual(event.neutral_pion_refresh, refresh + expected_neutral.refresh)
                observed_orders.add(event.charged_pion_refresh < event.neutral_pion_refresh)
                restored, *rest = undo_kaon_two_pion_chain(event, **route, **scales)
                self.assertEqual(rest, [boundary, -17, fifo, charged, neutral])
                self.assertEqual((restored.lines, restored.binding), (kaon.lines, kaon.binding))
                self.assertEqual((restored.constituents.up, restored.constituents.antistrange), (wire, antistrange))
                if not active:
                    self.assertEqual(restored, kaon)
                for original, recovered in ((state.amplitudes, restored.constituents.amplitudes),
                                            (retained, restored.constituents.retained)):
                    self.assertEqual(original.keys(), recovered.keys())
                    for mode in original:
                        self.assertAlmostEqual(original[mode], recovered[mode], places=14)
        self.assertEqual(observed_orders, {False, True})
