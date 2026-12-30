from itertools import combinations, product
from unittest import TestCase

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS
from pmk_charged_kaon_route import prepare_charged_kaon
from pmk_kaon_transition import BoundChargedKaon, charged_kaon_transition, undo_charged_kaon_transition
from pmk_meson_loop import prepare_colour_pair
from pmk_wire_schedule import WireLabel


class ChargedKaonTransitionTests(TestCase):
    def test_handoff_and_inverse_preserve_both_ports_and_all_parent_records(self) -> None:
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        lines = tuple((i, complex(i, 1 - i)) for i in range(7))
        binding = ('binding line', (1 - 2j, 0.125j))
        retained = prepare_colour_pair({(2, 5): 0.125 - 0.5j, (3, 2): 0j, (1, 4): 0.25j})
        for active, exchange, quarters, fifo, weak_port in product(
            (False, True), combinations(range(3), 2), range(4), ((), (7, -4, 6)), ({}, retained),
        ):
            with self.subTest(active=active, exchange=exchange, quarters=quarters, fifo=fifo, occupied=bool(weak_port)):
                up = WireLabel(1, 'up', active, 3)
                antistrange = WireLabel(0, 'down', not active, 6)
                state = prepare_charged_kaon(up, antistrange, {(2, 5): 0.75j, (5, 2): -0.5 + 0.25j, (7, 0): 0j})
                kaon = BoundChargedKaon(state._replace(retained=weak_port), lines, binding)
                settings = {'scale': 5, 'colour_exchange': exchange, 'phase_quarters': quarters}
                transition = charged_kaon_transition(
                    kaon, boundary, -17, fifo, refresh=43,
                    positron_start=('p+', 2), electron_neutrino_start=('nu_e', 5), **settings,
                )
                self.assertEqual(transition.refresh, 43)
                self.assertEqual(transition.positron, ('positron', 1, ('p+', 2)))
                self.assertEqual(transition.electron_neutrino, ('electron neutrino', 0, ('nu_e', 5)))
                self.assertEqual(transition.positron.charge + transition.electron_neutrino.charge, state.charge)
                self.assertEqual((transition.parent_exit.lines, transition.parent_exit.binding), (lines, binding))
                routed = transition.parent_exit.constituents
                self.assertEqual(routed.up, up._replace(active=not active))
                self.assertEqual(routed.antistrange, antistrange._replace(active=active))
                if active:
                    self.assertNotEqual(routed.amplitudes, state.amplitudes)
                    self.assertTrue(any(routed.retained.values()))
                else:
                    self.assertEqual((routed.amplitudes, routed.retained), (state.amplitudes, weak_port))
                self.assertEqual(transition.crossing.amplitudes, {0: boundary[1], 1: boundary[0]})
                self.assertEqual(transition.crossing.outgoing_record, 7 if fifo else 3)

                restored, restored_boundary, word, restored_fifo = undo_charged_kaon_transition(transition, **settings)
                self.assertEqual((restored_boundary, word, restored_fifo), (boundary, -17, fifo))
                self.assertEqual((restored.lines, restored.binding), (lines, binding))
                self.assertEqual((restored.constituents.up, restored.constituents.antistrange), (up, antistrange))
                if not active:
                    self.assertEqual(restored, kaon)
                for before, after in ((state.amplitudes, restored.constituents.amplitudes),
                                      (weak_port, restored.constituents.retained)):
                    self.assertEqual(set(after), set(before))
                    for mode, value in before.items():
                        self.assertAlmostEqual(after[mode], value, places=14)

    def test_requires_seven_parent_line_records(self) -> None:
        up, antistrange = WireLabel(1, 'up', True, 3), WireLabel(0, 'down', False, 6)
        state = prepare_charged_kaon(up, antistrange, {(2, 5): 1})
        with self.assertRaisesRegex(ValueError, 'seven parent line records'):
            charged_kaon_transition(
                BoundChargedKaon(state, tuple(range(6)), 'binding'), {0: {}, 1: {}}, 0, (),
                refresh=0, positron_start=(), electron_neutrino_start=(), scale=1, colour_exchange=(0, 1),
            )
