from itertools import product
from unittest import TestCase

from pmk_proton_route import prepare_proton_singlet, proton_route, singlet_junction
from pmk_wire_schedule import WireLabel


WIRES = (WireLabel(1, 'up', False, 2), WireLabel(1, 'down', True, 3), WireLabel(1, 'up', False, 7))
POSITIONS = ((0, 2, 0), (2, 0, 1), (1, 3, -1))


class ProtonRouteTests(TestCase):
    def test_closes_three_legs_at_the_minimum_length_junction(self) -> None:
        junction = singlet_junction(POSITIONS)
        self.assertEqual((junction.site, junction.leg_lengths, junction.total_length), ((1, 2, 0), (1, 4, 2), 7))
        spread = sum(max(axis) - min(axis) for axis in zip(*POSITIONS, strict=True))
        self.assertEqual(junction.total_length, spread)
        self.assertTrue(all(junction.total_length <= sum(
            abs(x - y) for point in POSITIONS for x, y in zip(point, candidate, strict=True)
        ) for candidate in product(range(-1, 5), repeat=3)))
        self.assertEqual(singlet_junction(((1, 2, 3),) * 3).total_length, 0)

    def test_joint_route_preserves_the_singlet_and_exactly_reverses(self) -> None:
        proton = prepare_proton_singlet(WIRES, POSITIONS, {(0, 3, 7): 0.5 + 0.5j, (6, 2, 5): 0.5 - 0.5j})
        self.assertEqual(len(proton.amplitudes), 12)
        for exchange in ((0, 1), (0, 2), (1, 2)):
            with self.subTest(exchange=exchange):
                crossed = proton_route(proton, colour_exchange=exchange)
                self.assertEqual(crossed.wires, tuple(wire._replace(active=not wire.active) for wire in WIRES))
                self.assertEqual((crossed.charge, crossed.junction), (1, proton.junction))
                self.assertEqual(crossed.amplitudes, {mode: -amplitude for mode, amplitude in proton.amplitudes.items()})
                self.assertAlmostEqual(sum(abs(amplitude) ** 2 for amplitude in crossed.amplitudes.values()), 1)
                for leg, colour in product(range(3), repeat=2):
                    population = sum(abs(amplitude) ** 2 for mode, amplitude in crossed.amplitudes.items()
                                     if mode[leg][0] == colour)
                    self.assertAlmostEqual(population, 1 / 3)
                self.assertEqual(proton_route(crossed, colour_exchange=exchange), proton)

    def test_rejects_incomplete_or_unclosed_colour_states(self) -> None:
        proton = prepare_proton_singlet(WIRES, POSITIONS, {(0, 3, 7): 1})
        mode = next(iter(proton.amplitudes))
        with self.assertRaisesRegex(ValueError, 'antisymmetric singlet'):
            proton_route(proton._replace(amplitudes={mode: 1}), colour_exchange=(0, 1))
        with self.assertRaisesRegex(ValueError, 'all three colours'):
            proton_route(proton._replace(amplitudes={((0, 0), (0, 3), (2, 7)): 1}), colour_exchange=(0, 1))
