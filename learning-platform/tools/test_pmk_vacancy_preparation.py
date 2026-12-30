from fractions import Fraction
from itertools import product
from unittest import TestCase
from unittest.mock import patch

import pmk_vacancy_preparation
from pmk_cycle import Service
from pmk_neutrino_bypass import NeutralWirePacket
from pmk_protocol_dispatch import ACTIVE_NEUTRINO, CHANNEL_INVENTORY, STERILE_VACANCY, ChannelCode, ProtocolSite, WirePacket
from pmk_vacancy_preparation import (
    prepare_and_dispatch_protocols, prepare_occupied_channels, run_prepared_protocol_cycle,
    undo_prepared_protocol_dispatch, undo_vacancy_preparation,
)
from pmk_wire_schedule import WireLabel


class VacancyPreparationTests(TestCase):
    def test_filter_and_inverse_on_every_lean_channel(self) -> None:
        for code in CHANNEL_INVENTORY:
            with self.subTest(code=code):
                source = {code: 1}
                prepared = prepare_occupied_channels(source)
                self.assertEqual(len(prepared.plus_ports), 4)
                self.assertEqual(prepared.occupied, {code: 0 if code == STERILE_VACANCY else 5 / 16})
                self.assertEqual(undo_vacancy_preparation(prepared), source)

    def test_retains_sterile_input_and_preserves_occupied_relative_phases(self) -> None:
        source = {code: complex(index - 2, 2**-40 * (index + 1)) for index, code in enumerate(CHANNEL_INVENTORY)}
        prepared = prepare_occupied_channels(source)
        self.assertEqual(prepared.occupied, {code: value * (5 / 16) if code != STERILE_VACANCY else 0
                                             for code, value in source.items()})
        for part, value in enumerate((source[STERILE_VACANCY].real, source[STERILE_VACANCY].imag)):
            self.assertEqual(prepared.plus_ports[0][STERILE_VACANCY, part, 0], Fraction(value))
            self.assertTrue(all(port[STERILE_VACANCY, part, 0] == 0 for port in prepared.plus_ports[1:]))
        self.assertEqual(undo_vacancy_preparation(prepared), source)

    def test_first_plus_port_is_stage_four_and_cannot_be_discarded(self) -> None:
        prepared = prepare_occupied_channels({ACTIVE_NEUTRINO: 1})
        # The active neutrino has hypercharge thirds -3: z^(4 * -3) = z³.
        self.assertEqual([prepared.plus_ports[0][ACTIVE_NEUTRINO, 0, exp] for exp in range(4)],
                         [Fraction(1, 2), 0, 0, Fraction(1, 2)])
        first = prepared.plus_ports[0].copy()
        first[ACTIVE_NEUTRINO, 0, 0] = Fraction(0)
        damaged = prepared._replace(plus_ports=(first, *prepared.plus_ports[1:]))
        with self.assertRaisesRegex(ValueError, 'fresh-input comparison'):
            undo_vacancy_preparation(damaged)

    def test_dispatch_and_preparation_restore_the_full_site_state_exactly(self) -> None:
        packets = {}
        for code, channel in CHANNEL_INVENTORY.items():
            if code == STERILE_VACANCY:
                continue
            protocol = 'neutral' if code == ACTIVE_NEUTRINO else channel.protocol
            wire = WireLabel(code.signed_label % 3, protocol, code.active, code.signed_label)
            packets[code] = WirePacket(wire, {0: 0.1 - 0.3j, 7: complex(code.signed_label, code.active)})
        sterile = NeutralWirePacket(WireLabel(2, 'neutral', False, 3), {0: 0.7j, 5: -0.11 + 0.03j})
        neighbour = WirePacket(WireLabel(0, 'neutral', True, 4), {4: -0.25j})
        empty = WirePacket(WireLabel(0, 'electron', False, 0), {})
        initial = {'a': ProtocolSite(packets, sterile), 'b': ProtocolSite({ACTIVE_NEUTRINO: neighbour}),
                   'c': ProtocolSite({ChannelCode(False, 1): empty})}
        forward = {'a': 'b', 'b': 'c', 'c': 'a'}
        dispatched = prepare_and_dispatch_protocols(initial, forward, colour_exchange=(0, 2))

        self.assertTrue(all(site.sterile is None and STERILE_VACANCY not in site.packets
                            for site in dispatched.state.values()))
        self.assertEqual(dispatched.state['b'].packets[ACTIVE_NEUTRINO].wire, packets[ACTIVE_NEUTRINO].wire)
        routed = dispatched.state['b'].packets[ACTIVE_NEUTRINO].amplitudes[0]
        self.assertEqual(routed, (Fraction(0.1) * Fraction(5, 16), Fraction(-0.3) * Fraction(5, 16)))
        self.assertNotEqual(routed[0], Fraction(0.1 * 5 / 16))
        self.assertTrue(all(len(ports) == 4 for banks in dispatched.plus_ports.values() for ports in banks.values()))
        self.assertEqual(dispatched.plus_ports['a'][0][0][STERILE_VACANCY, 1, 0], Fraction(0.7))
        self.assertEqual(undo_prepared_protocol_dispatch(dispatched, forward, colour_exchange=(0, 2)), initial)

        accesses = []

        class ObservedPackets(dict):
            def __getitem__(self, code):
                accesses.append(code)
                return super().__getitem__(code)

            def get(self, code, default=None):
                accesses.append(code)
                return super().get(code, default)

        def observe_prepared_sites(*args):
            return {site: cell._replace(packets=ObservedPackets(cell.packets))
                    for site, cell in filter_sites(*args).items()}

        def check_service(slot):
            expected = [slot.channel for cell in initial.values()
                        if slot.operation == 'dispatch' and slot.channel in cell.packets]
            self.assertEqual(accesses, expected, f'Prepared payload accesses at tick {slot.tick}')
            accesses.clear()

        filter_sites = pmk_vacancy_preparation._filtered_sites
        with patch.object(pmk_vacancy_preparation, '_filtered_sites', side_effect=observe_prepared_sites):
            scheduled, trace = run_prepared_protocol_cycle(initial, forward, colour_exchange=(0, 2), on_service=check_service)
        self.assertEqual(scheduled, dispatched)
        self.assertEqual(tuple(slot.tick for slot in trace), tuple(range(43)))
        self.assertEqual({slot.tick for slot in trace if slot.operation == 'idle'},
                         {1, 3, 5, 7, 9, 18, 27, 29, 31, 33, 42})
        services = [slot.service for slot in trace if slot.service is not None]
        self.assertEqual(len(services), 32)
        self.assertEqual(set(services), {Service(*values) for values in product(range(2), range(2), range(8))})
        self.assertTrue(all((slot.service is None) == (slot.operation == 'idle') for slot in trace))
        self.assertEqual([(slot.tick, slot.stage) for slot in trace if slot.operation == 'compare'],
                         [(2, 4), (4, 3), (6, 2), (8, 1)])
        colour_reads = {slot.channel: slot.tick for slot in trace if slot.operation == 'colour_read'}
        self.assertEqual(set(colour_reads), {code for code, channel in CHANNEL_INVENTORY.items() if channel.colour is not None})
        dispatches = [slot for slot in trace if slot.operation == 'dispatch']
        self.assertEqual(len(dispatches), 15)
        self.assertEqual({slot.channel for slot in dispatches}, CHANNEL_INVENTORY.keys() - {STERILE_VACANCY})
        self.assertTrue(all(slot.tick > colour_reads.get(slot.channel, 8) for slot in dispatches))
        self.assertEqual(undo_prepared_protocol_dispatch(scheduled, forward, colour_exchange=(0, 2)), initial)
