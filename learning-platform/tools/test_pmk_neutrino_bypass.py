from itertools import product
from unittest import TestCase

from pmk_neutrino_bypass import NeutralSite, NeutralWirePacket, neutrino_bypass
from pmk_wire_schedule import WireLabel, glued_crossing_amplitudes


class NeutrinoBypassTests(TestCase):
    def test_neutral_glued_exchange_has_a_sterile_partner(self) -> None:
        for generation, index in product(range(3), range(8)):
            with self.subTest(generation=generation, index=index):
                static = WireLabel(generation, 'neutral', False, index)
                active = static._replace(active=True)
                crossed = glued_crossing_amplitudes(static, {index: 1})
                self.assertEqual(crossed, (active, {index: 1}))
                self.assertEqual(glued_crossing_amplitudes(*crossed), (static, {index: 1}))

    def test_streams_a_coherent_packet_and_retains_the_sterile_register(self) -> None:
        forward = {'entry': 'middle', 'middle': 'exit', 'exit': 'entry'}
        for generation, index in product(range(3), range(8)):
            active = WireLabel(generation, 'neutral', True, index)
            packet = NeutralWirePacket(active, {index: 0.5, (index + 1) % 8: 0.5j})
            retained = NeutralWirePacket(active._replace(active=False), {index: -0.5j})
            initial = {'entry': NeutralSite(packet), 'middle': NeutralSite(sterile=retained), 'exit': NeutralSite()}
            arrived = neutrino_bypass(initial, forward)
            self.assertEqual(arrived, {'entry': NeutralSite(), 'middle': NeutralSite(packet, retained), 'exit': NeutralSite()})
            self.assertEqual(neutrino_bypass(arrived, forward, reverse=True), initial)

    def test_never_promotes_sterile_data_to_the_active_stream(self) -> None:
        sterile = NeutralWirePacket(WireLabel(0, 'neutral', False, 2), {2: 1})
        initial = {0: NeutralSite(sterile=sterile), 1: NeutralSite()}
        self.assertEqual(neutrino_bypass(initial, {0: 1, 1: 0}), initial)
        with self.assertRaisesRegex(ValueError, 'designated active or sterile wall'):
            neutrino_bypass({0: NeutralSite(active=sterile)}, {0: 0})
        electron = NeutralWirePacket(WireLabel(0, 'electron', True, 2), {2: 1})
        with self.assertRaisesRegex(ValueError, 'neutral channel'):
            neutrino_bypass({0: NeutralSite(active=electron)}, {0: 0})
