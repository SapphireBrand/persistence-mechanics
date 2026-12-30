from collections import Counter
from unittest import TestCase

from pmk_neutrino_bypass import NeutralWirePacket
from pmk_protocol_dispatch import (
    ACTIVE_NEUTRINO, CHANNEL_INVENTORY, STERILE_VACANCY, ChannelCode, ProtocolSite, WirePacket, dispatch_protocols,
)
from pmk_wire_schedule import WireLabel


class ProtocolDispatchTests(TestCase):
    def test_lean_inventory_has_eight_channels_of_each_handedness(self) -> None:
        left = ('neutrino', 'electron', 'up', 'down', 'up', 'down', 'up', 'down')
        right = (None, 'electron', 'up', 'down', 'up', 'down', 'up', 'down')
        self.assertEqual(len(CHANNEL_INVENTORY), 16)
        for active, handedness, protocols in ((True, 'left', left), (False, 'right', right)):
            for index, protocol in enumerate(protocols):
                channel = CHANNEL_INVENTORY[ChannelCode(active, index)]
                self.assertEqual((channel.protocol, channel.handedness, channel.colour),
                                 (protocol, handedness, None if index < 2 else index // 2 - 1))
        self.assertEqual(Counter(channel.protocol for channel in CHANNEL_INVENTORY.values()),
                         {'up': 6, 'down': 6, 'electron': 2, 'neutrino': 1, None: 1})

    def test_dispatches_all_fifteen_payload_channels_and_reverses(self) -> None:
        packets = {}
        for code, channel in CHANNEL_INVENTORY.items():
            if code == STERILE_VACANCY:
                continue
            protocol = 'neutral' if code == ACTIVE_NEUTRINO else channel.protocol
            index = code.signed_label
            packets[code] = WirePacket(WireLabel(index % 3, protocol, code.active, index),
                                       {index: complex(index + 1, code.active), (index + 1) % 8: -0.5j})
        neighbour = WirePacket(WireLabel(2, 'neutral', True, 3), {3: -0.5, 6: 0.5j})
        sterile = NeutralWirePacket(WireLabel(1, 'neutral', False, 6), {6: -0.5j})
        initial = {'a': ProtocolSite(packets), 'b': ProtocolSite({ACTIVE_NEUTRINO: neighbour}, sterile),
                   'c': ProtocolSite({})}
        forward = {'a': 'b', 'b': 'c', 'c': 'a'}
        dispatched = dispatch_protocols(initial, forward, colour_exchange=(0, 2))

        # Exchanging colours 0 and 2 takes the paired labels 2/3 to 6/7.
        swapped = (0, 1, 6, 7, 4, 5, 2, 3)
        expected_local = {ChannelCode(not code.active, swapped[code.signed_label]):
                          WirePacket(packet.wire._replace(active=not code.active), packet.amplitudes)
                          for code, packet in packets.items() if code != ACTIVE_NEUTRINO}
        self.assertEqual(dispatched, {'a': ProtocolSite(expected_local),
                                      'b': ProtocolSite({ACTIVE_NEUTRINO: packets[ACTIVE_NEUTRINO]}, sterile),
                                      'c': ProtocolSite({ACTIVE_NEUTRINO: neighbour})})
        self.assertEqual(dispatch_protocols(dispatched, forward, colour_exchange=(0, 2), reverse=True), initial)

    def test_rejects_sterile_payloads_and_mismatched_wire_labels(self) -> None:
        cases = (
            (STERILE_VACANCY, WireLabel(0, 'neutral', False, 0), 'sterile vacancy'),
            (ChannelCode(True, 1), WireLabel(0, 'electron', False, 0), 'handedness'),
            (ChannelCode(False, 3), WireLabel(0, 'up', False, 0), 'protocol'),
            (ChannelCode(True, 8), WireLabel(0, 'up', True, 0), 'Unknown channel'),
        )
        for code, wire, error in cases:
            with self.subTest(code=code, wire=wire), self.assertRaisesRegex(ValueError, error):
                state = {0: ProtocolSite({code: WirePacket(wire, {0: 1})})}
                dispatch_protocols(state, {0: 0}, colour_exchange=(0, 1))
