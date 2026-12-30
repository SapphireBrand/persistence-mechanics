from itertools import permutations, product
from random import Random
from unittest import TestCase
from unittest.mock import patch

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS
from pmk_charged_kaon_route import prepare_charged_kaon
from pmk_charged_pion_timing import ChargedPionDecaySelection
from pmk_kaon_three_pion_chain import (
    PionLeptonStarts, sample_timed_kaon_mixed_three_pion_chain, undo_kaon_mixed_three_pion_chain,
)
from pmk_kaon_transition import BoundChargedKaon
from pmk_meson_loop import prepare_colour_pair
from pmk_pion_route import PionState, prepare_pion_component
from pmk_pion_transition import (
    DalitzStarts,
    ChargedPionMuonTransition, ChargedPionState, ChargedPionTransition, NeutralPionDalitzTransition,
    NeutralPionDecaySelection, NeutralPionDoubleDalitzTransition, NeutralPionState, NeutralPionTransition,
    NeutralPionTwoPhotonTransition, undo_neutral_pion_dalitz_transition,
)
from pmk_wire_schedule import WireLabel


class KaonMixedThreePionChainTests(TestCase):
    def test_daughter_branches_and_finish_orders_restore_distinct_pions(self) -> None:
        up = WireLabel(1, 'up', True, 3)
        seeds = {(1, 6): 0.75j, (5, 2): -0.5 + 0.25j}
        charged = ChargedPionState(prepare_pion_component(up, WireLabel(1, 'down', False, 6), seeds), 'charged')
        first = NeutralPionState(PionState((prepare_pion_component(up, WireLabel(1, 'up', False, 6), seeds),)),
                                 (3, 7), ('first binding', 1j))
        second = first._replace(lines=(6, 0), binding=('second binding', 0.25 - 1j))
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        retained = prepare_colour_pair({(2, 5): 0.125 - 0.5j, (3, 2): 0j})
        settings = {'kaon_scale': 5, 'pion_scale': 7, 'colour_exchange': (0, 2), 'phase_quarters': 3}
        neutral_types = {
            'two_photon': NeutralPionTwoPhotonTransition, 'electron_positron': NeutralPionTransition,
            'dalitz': NeutralPionDalitzTransition, 'double_dalitz': NeutralPionDoubleDalitzTransition,
        }
        photon_pairs = (('A1', 'A2'), ('B1', 'B2'))
        dalitz_starts = (
            DalitzStarts(('Ae-', 'Ae+', 'Ag'), ('Ae1-', 'Ae1+', 'Ae2-', 'Ae2+')),
            DalitzStarts(('Be-', 'Be+', 'Bg'), ('Be1-', 'Be1+', 'Be2-', 'Be2+')),
        )
        charged_types = {'electron': ChargedPionTransition, 'muon': ChargedPionMuonTransition}
        for index, (charged_channel, first_channel, second_channel) in enumerate(product(charged_types, neutral_types, neutral_types)):
            active = bool(index % 2)
            wire, antistrange = WireLabel(1, 'up', active, 3), WireLabel(0, 'down', not active, 6)
            state = prepare_charged_kaon(wire, antistrange, seeds)
            kaon = BoundChargedKaon(state._replace(retained=retained), tuple(range(7)), ('kaon binding', 0.5j))
            fifo = () if index % 3 == 0 else (7, -4, 6)
            waits = tuple(permutations((5, 8, 13)))[index % 6]
            daughter_draws = (NeutralPionDecaySelection(waits[1], first_channel),
                              NeutralPionDecaySelection(waits[2], second_channel))
            with (patch('pmk_pion_transition.sample_charged_pion_decay_selection',
                        return_value=ChargedPionDecaySelection(waits[0], charged_channel)),
                  patch('pmk_pion_transition.sample_neutral_pion_decay_selection', side_effect=daughter_draws)):
                event = sample_timed_kaon_mixed_three_pion_chain(
                    kaon, boundary, -17, fifo, rng=Random(2026), refresh_seconds=1e-18, handoff_refresh=20,
                    positive_pion_start=charged, neutral_pion_starts=(first, second),
                    charged_product_starts=PionLeptonStarts('e+', 'nu_e', 'mu+', 'nu_mu'),
                    neutral_electron_start='e-', neutral_positron_start='e+',
                    neutral_photon_starts=photon_pairs, neutral_dalitz_starts=dalitz_starts, **settings,
                )
            self.assertIsInstance(event.charged_decay, charged_types[charged_channel])
            self.assertIsInstance(event.first_neutral_decay, neutral_types[first_channel])
            self.assertIsInstance(event.second_neutral_decay, neutral_types[second_channel])
            for decay, pair in zip((event.first_neutral_decay, event.second_neutral_decay), photon_pairs, strict=True):
                if isinstance(decay, NeutralPionTwoPhotonTransition):
                    self.assertEqual((decay.first_photon.start, decay.second_photon.start), pair)
            for decay, starts in zip((event.first_neutral_decay, event.second_neutral_decay), dalitz_starts, strict=True):
                if isinstance(decay, (NeutralPionDalitzTransition, NeutralPionDoubleDalitzTransition)):
                    restored = undo_neutral_pion_dalitz_transition(decay, scale=7, colour_exchange=(0, 2), phase_quarters=3)
                    expected = starts.single if isinstance(decay, NeutralPionDalitzTransition) else starts.double
                    self.assertEqual(restored[-1], expected)
            self.assertEqual(event.pion_refreshes, tuple(20 + wait for wait in waits))
            restored, *rest = undo_kaon_mixed_three_pion_chain(event, **settings)
            self.assertEqual(rest, [boundary, -17, fifo, charged, (first, second)])
            self.assertEqual((restored.lines, restored.binding), (kaon.lines, kaon.binding))
            self.assertEqual((restored.constituents.up, restored.constituents.antistrange), (wire, antistrange))
            if not active:
                self.assertEqual(restored, kaon)
            for original, recovered in ((state.amplitudes, restored.constituents.amplitudes),
                                        (retained, restored.constituents.retained)):
                self.assertEqual(original.keys(), recovered.keys())
                for mode in original:
                    self.assertAlmostEqual(original[mode], recovered[mode], places=14)
