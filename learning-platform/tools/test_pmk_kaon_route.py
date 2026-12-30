from itertools import product
from math import pi
from unittest import TestCase

from pmk_kaon_route import kaon_route, prepare_kaon
from pmk_wire_schedule import WireLabel


DOWN = WireLabel(1, 'down', True, 2)
ANTISTRANGE = WireLabel(0, 'down', False, 5)


class KaonRouteTests(TestCase):
    def test_every_joint_carrier_pair_keeps_its_placements_and_reverses(self) -> None:
        for left, right in product(range(8), repeat=2):
            with self.subTest(left=left, right=right):
                state = prepare_kaon(DOWN, ANTISTRANGE, {(left, right): 1})
                crossed = kaon_route(state, colour_exchange=(0, 2), phase_quarters=1)
                self.assertEqual(crossed.down, DOWN._replace(active=False))
                self.assertEqual(crossed.antistrange, ANTISTRANGE._replace(active=True))
                self.assertEqual(crossed.amplitudes, state.amplitudes)
                self.assertEqual(kaon_route(crossed, colour_exchange=(0, 2), phase_quarters=1), state)

    def test_keeps_the_cross_generation_ledger_separate_from_coherent_transport(self) -> None:
        state = prepare_kaon(DOWN, ANTISTRANGE, {(2, 5): 0.5 + 0.5j, (7, 0): -0.5 + 0.5j})
        for quarters in range(4):
            with self.subTest(quarters=quarters):
                crossed = kaon_route(state, colour_exchange=(0, 1), phase_quarters=quarters)
                self.assertEqual((crossed.charge, crossed.occupied_cells), (0, 7))
                self.assertEqual(crossed.generation_leak_ledger, -pi / 7)
                self.assertAlmostEqual(sum(abs(amplitude) ** 2 for amplitude in crossed.amplitudes.values()), 1)
                self.assertEqual(crossed.amplitudes, state.amplitudes)
                self.assertEqual(kaon_route(crossed, colour_exchange=(0, 1), phase_quarters=quarters), state)

    def test_rejects_a_pion_pair_and_wrong_kaon_handedness(self) -> None:
        state = prepare_kaon(DOWN, ANTISTRANGE, {(2, 5): 1})
        with self.assertRaisesRegex(ValueError, 'placement 0'):
            kaon_route(state._replace(antistrange=ANTISTRANGE._replace(generation=1)), colour_exchange=(0, 1))
        with self.assertRaisesRegex(ValueError, 'opposite walls'):
            kaon_route(state._replace(antistrange=ANTISTRANGE._replace(active=True)), colour_exchange=(0, 1))
