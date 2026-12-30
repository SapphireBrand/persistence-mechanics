from itertools import product
from unittest import TestCase

from pmk_electron_singlet import electron_singlet_route
from pmk_wire_schedule import WireLabel


class ElectronSingletTests(TestCase):
    def test_crosses_every_electron_basis_mode_and_returns_exactly(self) -> None:
        for generation, active, index in product(range(3), (False, True), range(8)):
            with self.subTest(generation=generation, active=active, index=index):
                wire = WireLabel(generation, 'electron', active, index)
                crossed = electron_singlet_route(wire, {index: 1})
                self.assertEqual(crossed.wire, wire._replace(active=not active))
                self.assertEqual(crossed.amplitudes, {index: 1})
                self.assertEqual((crossed.charge, crossed.boundary_euler_characteristic, crossed.colour_bulk),
                                 (-1, 2, False))
                self.assertEqual(electron_singlet_route(*crossed), (wire, {index: 1}))

    def test_preserves_the_relative_phases_of_a_coherent_packet(self) -> None:
        amplitudes = {0: 0.5, 2: 0.5j, 5: -0.5, 7: -0.5j}
        for generation, active in product(range(3), (False, True)):
            wire = WireLabel(generation, 'electron', active, 2)
            crossed = electron_singlet_route(wire, amplitudes)
            self.assertEqual(crossed.amplitudes, amplitudes)
            self.assertEqual(electron_singlet_route(*crossed), (wire, amplitudes))

    def test_excludes_the_other_protocols_and_invalid_carriers(self) -> None:
        for protocol, active in product(('neutral', 'up', 'down'), (False, True)):
            with self.assertRaisesRegex(ValueError, 'electron wire'):
                electron_singlet_route(WireLabel(0, protocol, active, 0), {0: 1})
        with self.assertRaisesRegex(ValueError, 'amplitude carrier indices'):
            electron_singlet_route(WireLabel(0, 'electron', False, 0), {8: 1})
