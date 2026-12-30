from itertools import permutations, product
from random import Random
from unittest import TestCase
from unittest.mock import patch

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS
from pmk_charged_kaon_route import prepare_charged_kaon
from pmk_charged_pion_timing import sample_charged_pion_decay_selection
from pmk_kaon_three_pion_chain import (
    PionLeptonStarts, sample_kaon_three_pion_refresh,
    sample_timed_kaon_three_pion_chain, undo_kaon_three_pion_chain,
)
from pmk_kaon_transition import BoundChargedKaon
from pmk_meson_loop import prepare_colour_pair
from pmk_pion_route import prepare_pion_component
from pmk_pion_transition import (
    ChargedPionMuonTransition, ChargedPionState, ChargedPionTransition, NegativePionMuonTransition, NegativePionTransition,
)
from pmk_wire_schedule import WireLabel


class KaonThreePionChainTests(TestCase):
    def test_requires_a_supplied_width(self) -> None:
        rng = Random(0)
        with self.assertRaisesRegex(ValueError, 'no partial width'):
            sample_kaon_three_pion_refresh(rng, refresh_seconds=0.125)
        with patch.object(rng, 'random', return_value=0.5):
            self.assertEqual(sample_kaon_three_pion_refresh(rng, refresh_seconds=0.125, rate_per_second=2), 3)
        with self.assertRaisesRegex(ValueError, 'must be positive'):
            sample_kaon_three_pion_refresh(rng, refresh_seconds=0.125, rate_per_second=0)

    def test_all_branch_combinations_and_finish_orders_reverse(self) -> None:
        pions = tuple(
            ChargedPionState(
                prepare_pion_component(WireLabel(1, quark, True, index), WireLabel(1, anti, False, index + 3),
                                       {(1, 6): (index + 1) * 0.25j, (5, 2): -0.5 + 0.25j}),
                ('pion binding', index),
            )
            for index, (quark, anti) in enumerate((('up', 'down'), ('up', 'down'), ('down', 'up')))
        )
        positives, negative = pions[:2], pions[2]
        starts = tuple(PionLeptonStarts(*(f'{index}-{product}' for product in ('e', 'nu_e', 'mu', 'nu_mu')))
                       for index in range(3))
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        retained = prepare_colour_pair({(2, 5): 0.125 - 0.5j, (3, 2): 0j, (1, 4): 0.25j})
        settings = {'kaon_scale': 5, 'pion_scale': 7, 'colour_exchange': (0, 2), 'phase_quarters': 3}
        dt = 1e-18
        finish_orders = set()
        for active, fifo, marks, waits in product((False, True), ((), (7, -4, 6)), product((0.0, 0.5), repeat=3),
                                                 permutations((0.2, 0.4, 0.6))):
            wire, antistrange = WireLabel(1, 'up', active, 3), WireLabel(0, 'down', not active, 6)
            state = prepare_charged_kaon(wire, antistrange, {(2, 5): 0.75j, (5, 2): -0.5 + 0.25j, (7, 0): 0j})
            kaon = BoundChargedKaon(state._replace(retained=retained), tuple(range(7)), ('kaon binding', 0.5j))
            prefix = (0.4, *(draw for pair in zip(waits, marks, strict=True) for draw in pair))
            rng = Random(2026)
            with patch.object(rng, 'random', side_effect=prefix):
                event = sample_timed_kaon_three_pion_chain(
                    kaon, boundary, -17, fifo, rng=rng, refresh_seconds=dt, rate_per_second=1e7, positive_pion_starts=positives,
                    negative_pion_start=negative, product_starts=starts, **settings,
                )
            with patch.object(rng, 'random', side_effect=prefix):
                first_refresh = sample_kaon_three_pion_refresh(rng, refresh_seconds=dt, rate_per_second=1e7)
                relative = tuple(sample_charged_pion_decay_selection(rng, refresh_seconds=dt).refresh for _ in pions)
            self.assertEqual(event.kaon_refresh, first_refresh)
            self.assertEqual(event.pion_refreshes, tuple(first_refresh + wait for wait in relative))
            finish_orders.add(tuple(sorted(range(3), key=event.pion_refreshes.__getitem__)))

            for index, decay in enumerate((event.first_positive_decay, event.second_positive_decay)):
                if marks[index] == 0:
                    self.assertIsInstance(decay, ChargedPionTransition)
                    self.assertEqual(decay.positron, ('positron', 1, starts[index].electron_branch_lepton))
                else:
                    self.assertIsInstance(decay, ChargedPionMuonTransition)
                    self.assertEqual(decay.positive_muon, ('positive muon', 1, starts[index].muon_branch_lepton))
            if marks[2] == 0:
                self.assertIsInstance(event.negative_decay, NegativePionTransition)
                self.assertEqual(event.negative_decay.electron, ('electron', -1, '2-e'))
                self.assertEqual(event.negative_decay.electron_antineutrino, ('electron antineutrino', 0, '2-nu_e'))
            else:
                self.assertIsInstance(event.negative_decay, NegativePionMuonTransition)
                self.assertEqual(event.negative_decay.negative_muon, ('negative muon', -1, '2-mu'))
                self.assertEqual(event.negative_decay.muon_antineutrino, ('muon antineutrino', 0, '2-nu_mu'))

            restored, *rest = undo_kaon_three_pion_chain(event, **settings)
            self.assertEqual(rest, [boundary, -17, fifo, positives, negative])
            self.assertEqual((restored.lines, restored.binding), (kaon.lines, kaon.binding))
            self.assertEqual((restored.constituents.up, restored.constituents.antistrange), (wire, antistrange))
            if not active:
                self.assertEqual(restored, kaon)
            for original, recovered in ((state.amplitudes, restored.constituents.amplitudes),
                                        (retained, restored.constituents.retained)):
                self.assertEqual(original.keys(), recovered.keys())
                for mode in original:
                    self.assertAlmostEqual(original[mode], recovered[mode], places=14)
        self.assertEqual(finish_orders, set(permutations(range(3))))
