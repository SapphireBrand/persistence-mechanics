from itertools import product
from math import pi, sqrt
from unittest import TestCase

from pmk_charged_kaon_route import charged_kaon_route, prepare_charged_kaon
from pmk_meson_loop import prepare_colour_pair
from pmk_wire_schedule import WireLabel


UP = WireLabel(1, 'up', True, 2)
ANTISTRANGE = WireLabel(0, 'down', False, 5)


class ChargedKaonRouteTests(TestCase):
    def test_active_leg_splits_each_signed_carrier_pair_and_reverses(self) -> None:
        for left, right in product(range(8), repeat=2):
            with self.subTest(left=left, right=right):
                state = prepare_charged_kaon(UP, ANTISTRANGE, {(left, right): 1})
                crossed = charged_kaon_route(state, colour_exchange=(0, 2), phase_quarters=1)
                self.assertEqual(crossed.up, UP._replace(active=False))
                self.assertEqual(crossed.antistrange, ANTISTRANGE._replace(active=True))
                self.assertEqual((crossed.charge, crossed.occupied_cells), (1, 7))
                for port in (crossed.amplitudes, crossed.retained):
                    self.assertEqual(port.keys(), state.amplitudes.keys())
                    self.assertAlmostEqual(sum(abs(value) ** 2 for value in port.values()), 0.5)
                restored = charged_kaon_route(crossed, colour_exchange=(0, 2), phase_quarters=1, reverse=True)
                self.assertEqual((restored.up, restored.antistrange), (UP, ANTISTRANGE))
                for mode, value in state.amplitudes.items():
                    self.assertAlmostEqual(restored.amplitudes[mode], value, places=14)
                    self.assertAlmostEqual(restored.retained.get(mode, 0), 0, places=14)

    def test_retains_existing_coherent_data_on_both_ports(self) -> None:
        state = prepare_charged_kaon(UP, ANTISTRANGE, {(2, 5): 0.5j, (7, 0): -0.5})
        state = state._replace(retained=prepare_colour_pair({(2, 5): 0.5, (3, 2): -0.5j}))
        for quarters in range(4):
            crossed = charged_kaon_route(state, colour_exchange=(0, 1), phase_quarters=quarters)
            self.assertAlmostEqual(sum(abs(value) ** 2 for port in (crossed.amplitudes, crossed.retained)
                                       for value in port.values()), 1)
            self.assertEqual((crossed.boundary_ledger, crossed.octet_ledger), (4 * pi, -1 / sqrt(2)))
            restored = charged_kaon_route(crossed, colour_exchange=(0, 1), phase_quarters=quarters, reverse=True)
            for before, after in ((state.amplitudes, restored.amplitudes), (state.retained, restored.retained)):
                for mode in before.keys() | after.keys():
                    self.assertAlmostEqual(after.get(mode, 0), before.get(mode, 0), places=14)

    def test_static_up_wall_bypasses_the_weak_leg(self) -> None:
        state = prepare_charged_kaon(UP._replace(active=False), ANTISTRANGE._replace(active=True), {(2, 5): 0.5j})
        crossed = charged_kaon_route(state, colour_exchange=(1, 2), phase_quarters=3)
        self.assertEqual((crossed.amplitudes, crossed.retained), (state.amplitudes, {}))
        self.assertEqual(charged_kaon_route(crossed, colour_exchange=(1, 2), phase_quarters=3, reverse=True), state)
        with self.assertRaisesRegex(ValueError, 'light up wire'):
            charged_kaon_route(state._replace(up=state.up._replace(protocol='down')), colour_exchange=(1, 2))
