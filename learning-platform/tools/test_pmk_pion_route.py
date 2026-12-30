from math import sqrt
from unittest import TestCase

from pmk_pion_route import PionState, pion_route, prepare_pion_component
from pmk_wire_schedule import WireLabel


class PionRouteTests(TestCase):
    def test_coherent_neutral_pion_closes_and_reverses(self) -> None:
        up = prepare_pion_component(WireLabel(1, 'up', True, 2), WireLabel(1, 'up', False, 5),
                                    {(2, 5): 0.5, (7, 0): 0.5j})
        down = prepare_pion_component(WireLabel(1, 'down', False, 3), WireLabel(1, 'down', True, 6),
                                      {(3, 6): -1 / sqrt(2)})
        pion = PionState((up, down))
        for quarters in range(4):
            with self.subTest(quarters=quarters):
                crossed = pion_route(pion, colour_exchange=(0, 2), phase_quarters=quarters)
                self.assertEqual(crossed.charge, 0)
                for original, result in zip(pion.components, crossed.components, strict=True):
                    self.assertEqual(result.quark, original.quark._replace(active=not original.quark.active))
                    self.assertEqual(result.antiquark, original.antiquark._replace(active=not original.antiquark.active))
                    self.assertEqual(result.amplitudes, original.amplitudes)
                self.assertAlmostEqual(sum(abs(amplitude) ** 2 for component in crossed.components
                                           for amplitude in component.amplitudes.values()), 1)
                for colour in range(3):
                    population = sum(abs(amplitude) ** 2 for component in crossed.components
                                     for (left, _), amplitude in component.amplitudes.items() if left[0] == colour)
                    self.assertAlmostEqual(population, 1 / 3)
                self.assertEqual(pion_route(crossed, colour_exchange=(0, 2), phase_quarters=quarters), pion)

    def test_rejects_mismatched_legs_and_non_singlet_inputs(self) -> None:
        quark = WireLabel(1, 'up', True, 2)
        anti = WireLabel(1, 'up', False, 5)
        component = prepare_pion_component(quark, anti, {(2, 5): 1})
        for replacement in (anti._replace(active=True), anti._replace(generation=2), anti._replace(protocol='down')):
            with self.assertRaisesRegex(ValueError, 'opposite walls'):
                pion_route(PionState((component._replace(antiquark=replacement),)), colour_exchange=(0, 1))
        with self.assertRaisesRegex(ValueError, 'matching anticolour'):
            changed = component._replace(amplitudes={((0, 2), (1, 5)): 1})
            pion_route(PionState((changed,)), colour_exchange=(0, 1))
        with self.assertRaisesRegex(ValueError, 'coherent singlet'):
            changed = component._replace(amplitudes={((0, 2), (0, 5)): 1})
            pion_route(PionState((changed,)), colour_exchange=(0, 1))
