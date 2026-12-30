from fractions import Fraction
from itertools import product
from unittest import TestCase

from pmk_glued_crossing import carrier_frame, cross_glued_pair
from pmk_up_quark_route import up_quark_route
from pmk_wire_schedule import WireLabel


class UpQuarkRouteTests(TestCase):
    def test_colour_exchange_and_glued_crossing_on_every_basis_mode(self) -> None:
        for generation, active, colour, index in product(range(3), (False, True), range(3), range(8)):
            with self.subTest(generation=generation, active=active, colour=colour, index=index):
                wire = WireLabel(generation, 'up', active, index)
                other = (colour + 1) % 3
                state = up_quark_route(wire, {(colour, index): 1}, colour_exchange=(colour, other))
                self.assertEqual(state.wire, wire._replace(active=not active))
                self.assertEqual(state.amplitudes, {(other, index): 1})
                self.assertEqual((state.charge, state.manifold_dimension, state.colour_bulk), (Fraction(2, 3), 4, True))

                # Lean's encode_colour changes the channel factor alone.
                # Check that the root word carries that exact channel across.
                source = (generation + (-1 if active else 1)) % 3
                destination = (generation + (1 if active else -1)) % 3
                channel_index = 2 * (other + 1)
                left = carrier_frame(source, index)
                label = carrier_frame(source, channel_index)
                target = carrier_frame(destination, index)
                target_label = carrier_frame(destination, channel_index)
                self.assertEqual(cross_glued_pair(label + left if active else left + label, reverse=active),
                                 target + target_label if active else target_label + target)
                self.assertEqual(up_quark_route(*state, colour_exchange=(colour, other)),
                                 (wire, {(colour, index): 1}))

    def test_preserves_coherent_colour_amplitudes_and_load(self) -> None:
        wire = WireLabel(1, 'up', False, 2)
        amplitudes = {(0, 2): 0.5, (0, 6): -0.5j, (1, 3): 0.5j, (2, 7): -0.5}
        state = up_quark_route(wire, amplitudes, colour_exchange=(0, 2))
        self.assertEqual(state.amplitudes, {(2, 2): 0.5, (2, 6): -0.5j, (1, 3): 0.5j, (0, 7): -0.5})
        self.assertEqual(sum(abs(value) ** 2 for value in state.amplitudes.values()), 1)
        self.assertEqual(up_quark_route(*state, colour_exchange=(0, 2)), (wire, amplitudes))

        equal_load = {(0, 2): 1, (1, 2): 1j, (2, 2): -1}
        carried = up_quark_route(wire, equal_load, colour_exchange=(1, 2)).amplitudes
        self.assertEqual([abs(carried[colour, 2]) ** 2 / 3 for colour in range(3)], [1 / 3] * 3)

    def test_rejects_other_protocols_and_invalid_colour_addresses(self) -> None:
        with self.assertRaisesRegex(ValueError, 'up wire'):
            up_quark_route(WireLabel(0, 'down', False, 0), {(0, 0): 1}, colour_exchange=(0, 1))
        with self.assertRaisesRegex(ValueError, 'colour indices'):
            up_quark_route(WireLabel(0, 'up', False, 0), {(3, 0): 1}, colour_exchange=(0, 1))
        with self.assertRaisesRegex(ValueError, 'colour indices'):
            up_quark_route(WireLabel(0, 'up', False, 0), {(0, 0): 1}, colour_exchange=(0, 3))
