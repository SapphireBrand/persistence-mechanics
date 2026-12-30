from itertools import product
from unittest import TestCase

from pmk_neutron_route import neutron_route, prepare_neutron_singlet
from pmk_proton_route import singlet_junction
from pmk_wire_schedule import WireLabel


WIRES = (WireLabel(1, 'up', False, 2), WireLabel(1, 'down', True, 3), WireLabel(1, 'down', False, 7))
POSITIONS = ((1, 0, 1), (2, 3, -2), (-1, 3, 3))


class NeutronRouteTests(TestCase):
    def test_neutron_colour_closure_and_reversible_route(self) -> None:
        packet = {(0, 3, 7): 0.5 + 0.5j, (6, 2, 5): -0.5 + 0.5j}
        neutron = prepare_neutron_singlet(WIRES, POSITIONS, packet)
        self.assertEqual(len(neutron.amplitudes), 12)
        junction = singlet_junction(POSITIONS)
        self.assertEqual((junction.site, junction.leg_lengths, junction.total_length), ((1, 3, 1), (3, 4, 4), 11))
        for exchange in ((0, 1), (0, 2), (1, 2)):
            with self.subTest(exchange=exchange):
                crossed = neutron_route(neutron, colour_exchange=exchange)
                self.assertEqual(crossed.wires, tuple(wire._replace(active=not wire.active) for wire in WIRES))
                self.assertEqual((crossed.charge, crossed.baryon_number, crossed.junction), (0, 1, junction))
                self.assertEqual(crossed.amplitudes, {mode: -amplitude for mode, amplitude in neutron.amplitudes.items()})
                self.assertAlmostEqual(sum(abs(value) ** 2 for value in crossed.amplitudes.values()), 1)
                for leg, colour in product(range(3), repeat=2):
                    population = sum(abs(value) ** 2 for mode, value in crossed.amplitudes.items()
                                     if mode[leg][0] == colour)
                    self.assertAlmostEqual(population, 1 / 3)
                self.assertEqual(neutron_route(crossed, colour_exchange=exchange), neutron)

    def test_rejects_wrong_constituents_and_unclosed_colour(self) -> None:
        neutron = prepare_neutron_singlet(WIRES, POSITIONS, {(0, 3, 7): 1})
        for change, message in (({'protocol': 'up'}, 'two down wires'), ({'generation': 0}, 'placed generation 1')):
            changed = neutron._replace(wires=(*WIRES[:2], WIRES[2]._replace(**change)))
            with self.assertRaisesRegex(ValueError, message):
                neutron_route(changed, colour_exchange=(0, 1))
        mode = next(iter(neutron.amplitudes))
        with self.assertRaisesRegex(ValueError, 'antisymmetric singlet'):
            neutron_route(neutron._replace(amplitudes={mode: 1}), colour_exchange=(0, 1))
