from fractions import Fraction
from itertools import product
from unittest import TestCase

from pmk_down_quark_route import down_quark_route
from pmk_glued_crossing import carrier_frame, cross_glued_pair
from pmk_wire_schedule import WireLabel


class DownQuarkRouteTests(TestCase):
    def test_all_negative_colour_channels_cross_and_return(self) -> None:
        for generation, active, colour, index in product(range(3), (False, True), range(3), range(8)):
            with self.subTest(generation=generation, active=active, colour=colour, index=index):
                wire = WireLabel(generation, 'down', active, index)
                target_colour = (colour + 1) % 3
                exchange = (colour, target_colour)
                crossed = down_quark_route(wire, {(colour, index): 1}, colour_exchange=exchange)
                self.assertEqual(crossed.wire, wire._replace(active=not active))
                self.assertEqual(crossed.amplitudes, {(target_colour, index): 1})
                self.assertEqual((crossed.charge, crossed.manifold_dimension, crossed.colour_bulk),
                                 (Fraction(-1, 3), 4, True))

                source = (generation + (-1 if active else 1)) % 3
                destination = (generation + (1 if active else -1)) % 3
                negative_colour_index = 2 * (target_colour + 1) + 1
                before = carrier_frame(source, index)
                label = carrier_frame(source, negative_colour_index)
                after = carrier_frame(destination, index)
                output_label = carrier_frame(destination, negative_colour_index)
                self.assertEqual(cross_glued_pair(label + before if active else before + label, reverse=active),
                                 after + output_label if active else output_label + after)
                self.assertEqual(down_quark_route(*crossed, colour_exchange=exchange), (wire, {(colour, index): 1}))

    def test_keeps_the_tier_zero_load_separate_from_coherent_transport(self) -> None:
        wire = WireLabel(1, 'down', False, 2)
        amplitudes = {(0, 2): 0.5, (0, 6): -0.5j, (1, 3): 0.5j, (2, 7): -0.5}
        crossed = down_quark_route(wire, amplitudes, colour_exchange=(0, 2))
        restored = down_quark_route(*crossed, colour_exchange=(0, 2))
        self.assertEqual(crossed.amplitudes, {(2, 2): 0.5, (2, 6): -0.5j, (1, 3): 0.5j, (0, 7): -0.5})
        self.assertEqual(sum(abs(value) ** 2 for value in crossed.amplitudes.values()), 1)
        self.assertEqual(restored, (wire, amplitudes))
        for state in (crossed, restored):
            self.assertEqual((state.tier_zero_symmetry_load, state.tier_zero_geometric_load), (5, 9))

    def test_rejects_a_non_down_wire(self) -> None:
        with self.assertRaisesRegex(ValueError, 'down wire'):
            down_quark_route(WireLabel(0, 'up', False, 0), {(0, 0): 1}, colour_exchange=(0, 1))
