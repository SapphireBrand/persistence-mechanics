from itertools import combinations, permutations, product
from math import sqrt
from unittest import TestCase

import numpy as np
from numpy.linalg import det

from pmk_actual_root_repair import GLUE_CLASS_CARRIERS, LIVE_CARRIERS, RECORD_CARRIERS, root_pulse, root_reference_preparation
from pmk_cycle import Service
from pmk_flavor_crossing import rotate_flavor_amplitudes
from pmk_glued_crossing import (
    carrier_frame, carrier_vector, compact_swap, compact_swap_state, cross_glued_pair, parallel_swap_roots, parallel_swap_state,
    fused_address_zero_word, reflect_pair, shared_serial_swap_state,
)
from pmk_heavy_record_writer import (
    Record, Wire, heavy_record_writer, position_from_doublet, write_position_record, write_sector_record,
)
from pmk_open_reference_flow import BoundaryStreams, ReferenceRenewal, shared_reference_renewal, undo_open_reference_flow_tick
from pmk_neutrino_bypass import NeutralWirePacket
from pmk_protocol_dispatch import CHANNEL_INVENTORY, ACTIVE_NEUTRINO, STERILE_VACANCY, ProtocolSite, WirePacket
from pmk_record_transport import record_transport_tick, undo_record_transport_tick
from pmk_shared_protocol_wire_cycle import (
    COLOUR_LABEL_READ_REGISTERS, StaticReadBank, WireService, book_shared_protocol_cycle, fixed_static_colour_indices, run_shared_protocol_cycle,
    three_address_label_tables,
)
from pmk_static_flip import (
    apply_flip_pulse, apply_shared_flip_pulse, class_restricted_service_word, shared_class_restricted_flip,
    static_flip, static_flip_program,
)
from pmk_two_site_handoff import shared_carrier_handoff
from pmk_vacancy_preparation import (
    prepare_and_dispatch_protocols, protocol_cycle_schedule, toggle_colour_read, undo_prepared_protocol_dispatch,
)
from pmk_walk_reference_protocol import shift_stream
from pmk_wire_schedule import (
    _wall_class,
    Booking,
    CarrierBank,
    ChargedCurrentPulse,
    FUSED_ADDRESS_ZERO_BOOKINGS,
    FUSED_ADDRESS_ZERO_BYPASS_LOOP_BOOKINGS,
    FUSED_ADDRESS_ZERO_EXPORT_LOOP_BOOKINGS,
    FUSED_ADDRESS_ZERO_SHARED_FLIP_BOOKINGS,
    FreshRecord,
    FusedRouteRecord,
    OffsetTrigger,
    ReferenceNodeHandoff,
    WireLabel,
    WireRecords,
    gapped_crossing,
    glued_crossing,
    read_service_owner,
    record_gated_service_owner,
    record_service_label,
    shared_charged_current,
    shared_doublet_read,
    undo_gapped_crossing,
    validate_wire_schedule,
    wire_schedule,
)


BOOKINGS = (
    Booking('doublet', 0, 'recorded'),
    Booking('charged_current', 1, 'recorded'),
    Booking('match_first', 2, 'plus'),
    Booking('match_second', 3, 'plus'),
    Booking('offset', 4, 'recorded'),
    Booking('static_flip', 5, 'carrier'),
    Booking('gapped_crossing', 29, 'carrier'),
    Booking('node_enter', 41, 'carrier'),
    Booking('node_leave', 42, 'carrier'),
)
SCHEDULE = {
    'address': 2, 'horizon': 43, 'quarter_ticks': 1, 'short_flip': True, 'charged_current': True,
    'other_ticks': {booking.event: 1 for booking in BOOKINGS},
}

DIRECT_BOOKINGS = (
    Booking('position', 0, 'recorded'),
    Booking('sector', 1, 'recorded'),
    Booking('vacancy_probe', 2, 'minus'),
    Booking('static_flip', 3, 'carrier'),
    Booking('gapped_crossing', 27, 'carrier'),
    Booking('reference_flip', 39, 'recorded'),
)
DIRECT_SCHEDULE = {
    'address': 0, 'horizon': 63, 'quarter_ticks': 1, 'short_flip': True, 'charged_current': False,
    'other_ticks': {'position': 1, 'sector': 1, 'vacancy_probe': 1},
    'target': 'electron', 'controls': {'static_flip': lambda wire, records: wire},
}
FRESH_RECORD = FreshRecord((4, 2, 2, 2), (2, 4, 2, 2), Record(True, True))
SHARED_IDLE_PHASES = {1, 3, 5, 7, 9, 18, 27, 29, 31, 33, 42}
SHARED_NONZERO_BOOKINGS = tuple(booking._replace(start=2*i) for i, booking in enumerate(BOOKINGS[:6])) + (
    Booking('gapped_crossing', 19, 'carrier'), Booking('node_enter', 28, 'carrier'),
    Booking('node_leave', 30, 'carrier'), Booking('reference_renewal', 32, 'recorded'),
    Booking('gapped_return', 34, 'carrier'),
)
ADDRESS_TWO_ONLY = {'match_first', 'match_second', 'offset'}


class WireScheduleTests(TestCase):
    def test_reference_pulses_cannot_share_vector_endpoint_service_labels(self) -> None:
        # This is the direct endpoint assignment experiment. Lean leaves
        # admission of a compound multi-class service to a supplied rule.
        def labels_for(omitted, glue, carrier_indices):
            return {Service(sector, direction, carrier) for sector in range(2)
                    for direction, selected in enumerate(c for c in range(3) if c != omitted[sector])
                    if selected == glue for carrier in carrier_indices}

        roots = tuple(root for pair in parallel_swap_roots() for root in pair)
        vector_index = {carrier_vector(0, i): i for i in range(8)}
        conjugate = {i: tuple(x + 2 for x in carrier_vector(2, i)) for i in range(8)}
        reference_moves = {}
        reference_intervals = ((28, 1), (30, 1), (34, 3), (37, 3))
        for (start, duration), pulse in zip(reference_intervals, class_restricted_service_word(), strict=True):
            moved = {i for i, carrier in conjugate.items()
                     if apply_flip_pulse({carrier: 1}, pulse, glue_class=3)[carrier] != 1}
            self.assertTrue(moved)
            reference_moves.update(dict.fromkeys(range(start, start + duration), moved))

        possible_shared_phases = set()
        for omitted in product(range(3), repeat=2):
            with self.subTest(omitted=omitted):
                vector, spinor, conjugate_spinor = (labels_for(omitted, glue, range(8)) for glue in range(3))
                handoff = (conjugate_spinor | vector) & (vector | spinor)
                self.assertEqual(handoff, vector)
                for tick, moved in reference_moves.items():
                    reference = labels_for(omitted, 2, moved)
                    if tick in (28, 30):
                        other = handoff
                    else:
                        root = roots[3 - (tick - 34) // 2]
                        endpoints = {vector_index[root[:4]], vector_index[root[4:]]}
                        other = labels_for(omitted, 0, endpoints)
                    if reference & other:
                        possible_shared_phases.add(tick)
        self.assertEqual(possible_shared_phases, set())

        # With the two selected classes vector and conjugate-spinor in both
        # sectors, the bypass admits a 32-label table for these endpoint claims.
        forward, back = range(19, 27, 2), range(34, 42, 2)
        assigned = {tick: Service(0, 0, 2*i) for i, tick in enumerate(forward)}
        assigned.update({tick: Service(1, 0, 7 - 2*i) for i, tick in enumerate(back)})
        assigned.update({28: Service(0, 0, 1), 30: Service(1, 0, 0)})
        services = {Service(*values) for values in product(range(2), range(2), range(8))}
        self.assertTrue(set(assigned.values()) <= labels_for((1, 1), 0, range(8)))
        remaining = iter(sorted(services - set(assigned.values())))
        table = {tick: assigned[tick] if tick in assigned else next(remaining)
                 for tick in range(43) if tick not in SHARED_IDLE_PHASES}
        self.assertEqual(len(table), 32)
        self.assertEqual(set(table.values()), services)

        # Reserving every occupied tick requires eight additional services.
        self.assertEqual(len(table) + len(reference_moves), 40)
        # Even a launch-only rule puts distinct labels at phases 28, 30, and 34.
        self.assertEqual({start for start, _ in reference_intervals} & {28, 30, *back}, {28, 30, 34})

        class_direct_claims = 0
        vector_carriers = {i: tuple(x + 2 for x in carrier_vector(0, i)) for i in range(8)}
        for pulse in class_restricted_service_word():
            vector_moves = {i for i, carrier in vector_carriers.items()
                            if apply_flip_pulse({carrier: 1}, pulse, glue_class=1)[carrier] != 1}
            conjugate_moves = {i for i, carrier in conjugate.items()
                               if apply_flip_pulse({carrier: 1}, pulse, glue_class=3)[carrier] != 1}
            for omitted in product(range(3), repeat=2):
                self.assertFalse(labels_for(omitted, 0, vector_moves) & labels_for(omitted, 2, conjugate_moves))
            self.assertTrue(vector_moves and conjugate_moves)
            class_direct_claims += pulse.half_quarters // 2
        self.assertEqual(len(table) + class_direct_claims, 40)

        # Launch by refresh phase, as in ClockControlledRoot. The label
        # bijection accounts for the active ticks independently of dispatch.
        # A distinct second factor tags each bank in this E8 encoding.
        family_roots = ((1, 0, -1, 0), (1, 0, 1, 0), (0, 1, 0, -1), (0, 1, 0, 1))
        launches = dict(zip((10, 11, 12, 15), class_restricted_service_word(), strict=True))
        dispatch, completions = {}, {}
        for tick, pulse in launches.items():
            root = tuple(2 * x for x in family_roots[pulse.root_index]) + (0,) * 4
            last_tick = tick + pulse.half_quarters // 2 - 1
            dispatch.update(dict.fromkeys(range(tick, last_tick + 1), root))
            completions[last_tick] = pulse
        self.assertEqual(list(dispatch), list(range(10, 18)))
        active = set(range(43)) - SHARED_IDLE_PHASES
        self.assertTrue(all((tick + 1) % 43 in active for tick in SHARED_IDLE_PHASES))

        # A matching of free labels to root-fixed carriers. The search also
        # kept the eight physical antipodal pairs distinct. Use the vector
        # bank at address 2 and the conjugate-spinor bank at the label's sector.
        fixed_labels = dict(zip(dispatch, (
            Service(0, 0, 5), Service(0, 0, 3), Service(0, 1, 0), Service(0, 1, 2),
            Service(1, 1, 0), Service(0, 0, 7), Service(0, 1, 1), Service(0, 1, 3),
        ), strict=True))
        fixed_booking = assigned | fixed_labels
        self.assertEqual(len(fixed_booking), len(assigned) + len(fixed_labels))
        self.assertEqual(len(set(fixed_booking.values())), len(fixed_booking))
        fixed_table = fixed_booking | dict(zip(sorted(active - fixed_booking.keys()),
                                               sorted(services - set(fixed_booking.values())), strict=True))
        self.assertEqual(fixed_table.keys(), active)
        self.assertEqual(set(fixed_table.values()), services)
        # One orientation of each D4 root, in doubled E8 coordinates.
        channel_roots = tuple(
            tuple(2 if axis == first else 2 * sign if axis == second else 0 for axis in range(4)) + (0,) * 4
            for first, second in combinations(range(4), 2) for sign in (-1, 1)
        )
        phase_only_ticks = (12, 13, 14, 16, 17)
        conjugate_services = sorted(label for label in services if label.direction == 1)
        vector_modes = [carrier_vector(0, index) + (0,) * 4 for index in range(8)]

        def phase_moves_label(tick, label):
            point = carrier_vector(2, label.carrier_address) + (0,) * 4
            return reflect_pair(point, dispatch[tick]) != point

        for tick in phase_only_ticks:
            root = dispatch[tick]
            fixed_vector = [point for point in vector_modes if reflect_pair(point, root) == point]
            protected_roots = [candidate for candidate in channel_roots
                               if sum(x * y for x, y in zip(root, candidate)) == 0
                               and all(reflect_pair(point, candidate) == point for point in fixed_vector)]
            self.assertTrue(protected_roots)
            for label in conjugate_services:
                point = carrier_vector(2, label.carrier_address) + (0,) * 4
                if phase_moves_label(tick, label):
                    self.assertTrue(all(reflect_pair(point, candidate) == point for candidate in protected_roots))

        # Reordering just the five match labels cannot cover all five bypass
        # ticks. Borrow one label from a tick with no fixed endpoint assignment.
        match_labels = tuple(fixed_table[tick] for tick in phase_only_ticks)
        self.assertEqual(max(sum(phase_moves_label(tick, label) for tick, label in zip(phase_only_ticks, order))
                             for order in permutations(match_labels)), 4)
        self.assertNotIn(35, fixed_booking)
        bypass_table = fixed_table | {12: fixed_table[16], 13: fixed_table[17], 14: fixed_table[35],
                                      16: fixed_table[12], 17: fixed_table[13], 35: fixed_table[14]}
        self.assertEqual(bypass_table.keys(), active)
        self.assertEqual(set(bypass_table.values()), services)
        self.assertTrue(all(bypass_table[tick] == label for tick, label in assigned.items()))
        self.assertTrue(all(phase_moves_label(tick, bypass_table[tick]) for tick in phase_only_ticks))
        self.assertEqual((fixed_table, bypass_table), three_address_label_tables())
        native_repair_root = (2, -2, 0, 0, 0, 0, 0, 0)
        # The four simple reflections in ChannelSymmetry generate the even
        # signed permutations. These preserve each glue class individually.
        weyl = tuple((axes, signs) for axes in permutations(range(4))
                     for signs in product((-1, 1), repeat=4) if signs.count(-1) % 2 == 0)
        self.assertEqual(len(weyl), 192)

        def transform(vector, symmetry):
            axes, signs = symmetry
            return tuple(sign * vector[axis] for axis, sign in zip(axes, signs))

        def root_line(root):
            return max(root, tuple(-coordinate for coordinate in root))

        # Both completions retain the other endpoint assignments. Swap the
        # classes of all launch labels to check they play no role in dispatch.
        fill_phases = (*launches, *sorted(active - assigned.keys() - launches.keys()))
        tables = []
        for direction in range(2):
            free_labels = sorted(services - set(assigned.values()), key=lambda label: (label.direction != direction, label))
            table = assigned | dict(zip(fill_phases, free_labels, strict=True))
            self.assertEqual(len(table), 32)
            self.assertEqual(set(table.values()), services)
            self.assertEqual(table.keys(), active)
            self.assertTrue(dispatch.keys() <= table.keys())
            self.assertTrue(all(table[tick].direction == direction for tick in launches))
            tables.append(table)

        for classes in ({0: 3, 1: 3, 2: 1}, {0: 3, 1: 3, 2: 1, 3: 3}):
            witnesses = {address: carrier_vector(glue - 1, address) for address, glue in classes.items()}
            self.assertEqual(len(set(witnesses.values())), len(classes))
            # Tick 12 has a sector-zero label and a first-factor phase root.
            # A Weyl action on the second factor fixes both inputs but can
            # exchange the two eligible static-bank spectators.
            self.assertEqual((fixed_table[12].sector, fixed_table[12].direction), (0, 1))
            self.assertEqual(dispatch[12][4:], (0,) * 4)
            self.assertTrue(any(transform(witnesses[0], symmetry) == witnesses[1]
                                and transform(witnesses[1], symmetry) == witnesses[0] for symmetry in weyl))
            tagged = {(address, tuple(x + 2 for x in carrier_vector(glue - 1, i))): complex(address + 1, i - 2)
                      for address, glue in classes.items() for i in range(8)}
            initial = {tuple(x - 2 for x in carrier) + witnesses[address]: amp
                       for (address, carrier), amp in tagged.items()}

            def quarter_turn(state, root, phase):
                return {point: root_pulse((amp, state[reflect_pair(point, root)]), phase)[0]
                        for point, amp in state.items()}

            # A channel that swaps a root-moved mode with a root-fixed one
            # cannot be co-issued as an order-independent same-bank operation.
            for tick in launches:
                root = dispatch[tick]
                moved = next(point for point in initial if reflect_pair(point, root) != point)
                fixed = next(point for point in initial if reflect_pair(point, root) == point)
                route = {point: point for point in initial} | {moved: fixed, fixed: moved}
                basis = dict.fromkeys(initial, 0j) | {fixed: 1}
                self.assertNotEqual(shift_stream(quarter_turn(basis, root, -1j), route),
                                    quarter_turn(shift_stream(basis, route), root, -1j))

            # Use a full D4 root reflection on the selected existing bank.
            # Its entire moving support must lie in the phase root's fixed set.
            plans = {0: {}, 4: {}}
            preserving_roots = {}
            for tick in dispatch:
                label = fixed_table[tick]
                bank = label.sector if label.direction else 2
                carrier = carrier_vector(classes[bank] - 1, label.carrier_address)
                left = carrier + witnesses[bank]
                right = tuple(-coordinate for coordinate in carrier) + witnesses[bank]
                self.assertIn(left, initial)
                self.assertTrue(all(reflect_pair(left, root) != right for root in channel_roots))
                modes = {point for point in initial if point[4:] == witnesses[bank]}
                fixed = {point for point in modes if reflect_pair(point, dispatch[tick]) == point}
                repair_moves = {point for point in modes if reflect_pair(point, native_repair_root) != point}
                self.assertFalse(repair_moves <= fixed)
                self.assertTrue(all(reflect_pair(point, native_repair_root) not in fixed
                                    for point in repair_moves & fixed))
                possible = []
                for root in channel_roots:
                    moves = {point: reflect_pair(point, root) for point in modes
                             if reflect_pair(point, root) != point}
                    if left in moves and moves.keys() <= fixed and set(moves.values()) <= fixed:
                        possible.append((root, moves))
                self.assertEqual(len(possible), 2)
                phase_root = dispatch[tick][:4]
                stabilizer = [symmetry for symmetry in weyl if transform(carrier, symmetry) == carrier
                              and root_line(transform(phase_root, symmetry)) == root_line(phase_root)]
                self.assertEqual(len(stabilizer), 4)
                other_glue = 0 if label.direction else 2
                other_modes = [carrier_vector(other_glue, i) + (0,) * 4 for i in range(8)]
                other_fixed = [point for point in other_modes if reflect_pair(point, dispatch[tick]) == point]
                self.assertEqual(len(other_fixed), 4)
                for channel_root, moves in possible:
                    self.assertTrue(all(root_line(transform(channel_root[:4], symmetry)) == channel_root[:4]
                                        for symmetry in stabilizer))
                    self.assertEqual(sum(x * y for x, y in zip(channel_root, dispatch[tick])), 0)
                    self.assertEqual(len(moves), 4)
                    self.assertTrue(all(moves[target] == source for source, target in moves.items()))
                    moved_in_other_class = sum(reflect_pair(point, channel_root) != point for point in other_fixed)
                    self.assertNotIn(tick, plans[moved_in_other_class])
                    plans[moved_in_other_class][tick] = {point: point for point in initial} | moves
                    if moved_in_other_class == 0:
                        preserving_roots[tick] = channel_root

            # The caller supplies the executing wire's address as control data.
            # Its wall and generation check the class. Identical wire labels
            # at different addresses still refer to different resident banks.
            protocol = 'electron' if 3 in classes else 'neutral'
            wires = {address: WireLabel(address or 1, protocol if address < 2 else 'electron', False, 3)
                     for address in range(3)}
            self.assertEqual(wires[0], wires[1])
            wire_plans = []
            for conjugate_owner in (0, 1):
                routes = {}
                for tick, root in preserving_roots.items():
                    label = fixed_table[tick]
                    address = conjugate_owner if label.direction else 2
                    wire = wires[address]
                    glue = _wall_class(wire.generation, wire.active)
                    self.assertEqual(glue, (1, 3)[label.direction])
                    self.assertEqual(glue, classes[address])
                    spectator = witnesses[address]
                    route = {point: reflect_pair(point, root) if point[4:] == spectator else point
                             for point in initial}
                    moved = {point for point, target in route.items() if point != target}
                    self.assertEqual(len(moved), 4)
                    self.assertIn(carrier_vector(glue - 1, label.carrier_address) + spectator, moved)
                    self.assertTrue(all(reflect_pair(point, dispatch[tick]) == point for point in moved))
                    routes[tick] = route
                wire_plans.append(routes)
            self.assertNotEqual(*wire_plans)

            # Generate the early records, including the fused wire's real
            # sector visit. The caller supplies no service-to-owner table.
            doublets = shared_doublet_read(wires)
            reads = {address: WireRecords(doublet=result) for address, result in doublets.items()}
            self.assertEqual(doublets[0], doublets[1])
            with self.assertRaisesRegex(ValueError, 'unique service owner'):
                read_service_owner(3, wires, reads)
            selected = FRESH_RECORD.selected
            export_input = (Record(False, True),)
            owner_records = wire_schedule(
                wires[0], FUSED_ADDRESS_ZERO_SHARED_FLIP_BOOKINGS, address=0, horizon=43, quarter_ticks=1,
                short_flip=True, charged_current=False, fused_address_zero=True, share_fused_flip=True,
                other_ticks={'position': 1, 'sector': 1, 'record_export': 1}, target='electron',
                static_amplitudes={carrier: amp for (address, carrier), amp in tagged.items() if address == 0},
                reference_amplitudes={carrier: amp for (address, carrier), amp in tagged.items() if address == 3},
                position_doublet=doublets[0], export_buffer=export_input, fresh_record=FRESH_RECORD,
            )
            sector = next(step for step in owner_records if step.booking.event == 'sector')
            self.assertEqual((sector.booking.start, sector.end), (2, 3))
            completed = sector.records.heavy_record
            self.assertEqual(completed, Record(True, 3 in classes))
            export = owner_records[-1]
            self.assertEqual(export.booking.start, 40)
            self.assertIsNone(export.records.heavy_record)
            issued = export.records.record_export
            recovered, restored_buffer = undo_record_transport_tick(issued.outgoing, issued.buffer)
            self.assertEqual(restored_buffer, export_input)
            self.assertEqual(recovered, FusedRouteRecord(completed, 'matched' if 3 in classes else 'bypass'))
            reads[0] = sector.records
            self.assertEqual(read_service_owner(1, wires, reads), 2)
            self.assertEqual(read_service_owner(3, wires, reads), 0)
            with self.assertRaisesRegex(ValueError, 'unique service owner'):
                read_service_owner(3, wires, reads | {1: sector.records})
            self.assertIsNone(record_gated_service_owner(3, wires, {
                1: sector.records, 0: WireRecords(doublet=doublets[0]),
            }, selected))

            read_plan, gated_plan = {}, {}
            for tick, root in preserving_roots.items():
                glue_class = (1, 3)[fixed_table[tick].direction]
                address = read_service_owner(glue_class, wires, reads)
                spectator = witnesses[address]
                route = {point: reflect_pair(point, root) if point[4:] == spectator else point for point in initial}
                read_plan[tick] = route
                gated_address = record_gated_service_owner(glue_class, wires, reads, selected)
                if gated_address is not None:
                    self.assertEqual(gated_address, address)
                    gated_plan[tick] = route
            self.assertEqual(read_plan, wire_plans[0])
            if 3 in classes:
                self.assertEqual(gated_plan, read_plan)
            else:
                self.assertEqual(gated_plan.keys(), {10, 11, 15})
                phase_only = dispatch.keys() - gated_plan.keys()
                self.assertEqual(phase_only, set(phase_only_ticks))
                self.assertTrue(phase_only <= fixed_table.keys())
                # Audit possible typed landings without measuring the walk.
                # TickRegistration drops returns and merges equal pairs.
                for tick in phase_only:
                    root = dispatch[tick]
                    event_type = ('phase_root', root)
                    weights = {}
                    for source in initial:
                        basis = dict.fromkeys(initial, 0j) | {source: 1}
                        output = quarter_turn(basis, root, -1j)
                        landing = reflect_pair(source, root)
                        word = [(event_type, target) for target, amplitude in output.items() if amplitude]
                        registered = {step for step in word if step[1] != source}
                        self.assertEqual(registered, {(event_type, landing)} if landing != source else set())
                        weights[source] = sum(output[target].real ** 2 + output[target].imag ** 2
                                              for _, target in registered)
                        self.assertEqual(weights[source], 0.5 if landing != source else 0)
                    self.assertEqual(sum(weights.values()) / len(weights), 0.25)
                    label = fixed_table[tick]
                    bank = read_service_owner(3, wires, reads)
                    channel_mode = carrier_vector(2, label.carrier_address) + witnesses[bank]
                    self.assertEqual(weights[channel_mode], 0)
                    moved_label = bypass_table[tick]
                    moved_mode = carrier_vector(2, moved_label.carrier_address) + witnesses[bank]
                    self.assertEqual(weights[moved_mode], 0.5)
                    even_state = dict.fromkeys(initial, 1)
                    self.assertEqual(quarter_turn(even_state, root, -1j), even_state)

            # Both geometric choices fit. The second class distinguishes the
            # roots, but symmetry supplies no preference between the two rules.
            def selected_labels(record):
                return {tick: label for tick in range(43)
                        if (label := record_service_label(
                            tick, record if sector.end <= tick < export.booking.start else None, selected,
                            matched=fixed_table, bypass=bypass_table,
                        )) is not None}

            first_difference = min(tick for tick in active if fixed_table[tick] != bypass_table[tick])
            self.assertEqual(first_difference, 12)
            with self.assertRaisesRegex(ValueError, 'completed record'):
                selected_labels(None)
            branch_table = selected_labels(completed)
            self.assertEqual(branch_table, fixed_table if 3 in classes else bypass_table)
            self.assertEqual(branch_table.keys(), active)
            self.assertEqual(set(branch_table.values()), services)
            # Inverse selection uses the FIFO payload, not the old local record
            # or the route tag. The reversed binding recovers every phase.
            reverse_table = selected_labels(recovered.record)
            phase_by_label = {label: tick for tick, label in reverse_table.items()}
            self.assertEqual([phase_by_label[branch_table[tick]] for tick in sorted(active)], sorted(active))
            for routes, service_table, inverse_table in (
                (plans[0], fixed_table, fixed_table), (plans[4], fixed_table, fixed_table),
                (read_plan, fixed_table, fixed_table), (gated_plan, branch_table, reverse_table),
            ):
                self.assertTrue(routes.keys() <= dispatch.keys())
                state = initial.copy()
                shared = set()
                for tick in range(43):
                    if tick not in service_table:
                        self.assertNotIn(tick, dispatch)
                        self.assertNotIn(tick, routes)
                    if tick in dispatch:
                        root = dispatch[tick]
                        after_root = quarter_turn(state, root, -1j)
                        if tick not in routes:
                            self.assertTrue(any(abs(state[point]) ** 2 != abs(after_root[point]) ** 2
                                                for point in state))
                            state = after_root
                            continue
                        route = routes[tick]
                        after_both = shift_stream(after_root, route)
                        self.assertNotEqual(after_both, after_root)
                        self.assertEqual(after_both, quarter_turn(shift_stream(state, route), root, -1j))
                        state = after_both
                        shared.add(tick)
                self.assertEqual(shared, routes.keys())
                self.assertEqual(state.keys(), initial.keys())
                if 3 in classes:
                    reference = {(3, carrier): amp for (address, carrier), amp in tagged.items() if address == 3}
                    flipped = shared_class_restricted_flip(reference, glue_classes={3: 3})
                    self.assertEqual({carrier: amp for carrier, amp in state.items() if carrier[4:] == witnesses[3]},
                                     {tuple(x - 2 for x in carrier) + witnesses[3]: amp
                                      for (_, carrier), amp in flipped.items()})
                for tick in sorted(inverse_table, reverse=True):
                    if tick not in dispatch:
                        continue
                    if tick in routes:
                        state = shift_stream(state, routes[tick])
                    state = quarter_turn(state, dispatch[tick], 1j)
                self.assertEqual(state, initial)

            # Give every channel a nonidentity, reversible hop on its own
            # two stream registers. This is a supplied ownership model.
            swap = {0: 1, 1: 0}
            channel_inputs = {label: {0: i + 1, 1: -(i + 1)} for i, label in enumerate(sorted(services))}
            for table in tables:
                state, amplitudes, channels = dict(initial), tagged, channel_inputs.copy()
                idle, serviced, shared = set(), set(), set()
                for tick in range(43):
                    label = table.get(tick)
                    if label is None:
                        self.assertNotIn(tick, dispatch)
                        idle.add(tick)
                        continue
                    channels[label] = shift_stream(channels[label], swap)
                    self.assertNotEqual(channels[label], channel_inputs[label])
                    serviced.add(label)
                    if tick in dispatch:
                        state = quarter_turn(state, dispatch[tick], -1j)
                        shared.add(tick)
                    if tick in completions:
                        amplitudes = apply_shared_flip_pulse(amplitudes, completions[tick], glue_classes=classes)
                        self.assertEqual(state, {tuple(x - 2 for x in carrier) + witnesses[address]: amp
                                                 for (address, carrier), amp in amplitudes.items()})
                self.assertEqual(idle, SHARED_IDLE_PHASES)
                self.assertEqual(serviced, services)
                self.assertEqual(shared, set(range(10, 18)))
                for tick, label in sorted(table.items(), reverse=True):
                    if tick in dispatch:
                        state = quarter_turn(state, dispatch[tick], 1j)
                    channels[label] = shift_stream(channels[label], swap)
                self.assertEqual(state, initial)
                self.assertEqual(channels, channel_inputs)

    def test_static_doublet_port_matches_the_position_writer_on_each_protocol(self) -> None:
        for axis, protocol in enumerate(('neutral', 'electron', 'up', 'down')):
            read = shared_doublet_read({0: WireLabel(1, protocol, False, 3)})[0][1]
            for seed in (*LIVE_CARRIERS, *RECORD_CARRIERS):
                self.assertEqual(position_from_doublet(axis, seed, plus=read.plus[0], minus=read.minus[0]),
                                 write_position_record(axis, seed))

    def test_three_routes_share_operations_and_check_contention(self) -> None:
        seed = {LIVE_CARRIERS[0]: 1}
        completed = Record(True, True)
        trigger = OffsetTrigger(-1, (1, 1, 1), 0.25)
        labels = {address: WireLabel(address or 1, 'electron', False, 3) for address in range(3)}
        labels[1] = labels[1]._replace(protocol='up')
        glue = {0: 2, 1: 2, 2: 0}
        banks, waves = {}, {}
        for address, source in glue.items():
            carrier = carrier_frame(source, 0)
            channel = carrier_frame(source, 2 if address == 1 else 1)
            banks[address] = {tuple(x + 2 for x in carrier): 1 + address * 1j}
            waves[address] = {carrier + channel: 0.5, channel + channel: 0.5j if address == 1 else -0.5j}
        reference_bank = dict(banks[0])
        node_banks = {address: dict(banks[address]) for address in (1, 2)}
        receivers = {address: {} for address in (1, 2)}
        node_routes = {address: {
            tuple(x + 2 for x in carrier_frame(glue[address], i)):
            tuple(x + 2 for x in carrier_frame(destination, i)) for i in range(8)
        } for address, destination in ((1, 0), (2, 1))}
        export_buffer = (Record(False, False), Record(True, False))
        crossing_starts = tuple(range(19, 27, 2)) + tuple(range(34, 42, 2))
        # As in the standalone service assignment, both serial crossings
        # request the same fixed vector-root endpoint labels at launch.
        swap_services = dict(zip(crossing_starts, (
            *(Service(0, 0, carrier) for carrier in range(0, 8, 2)),
            *(Service(1, 0, carrier) for carrier in range(7, 0, -2)),
        ), strict=True))
        cases = (('electron', trigger), ('electron', None), ('down', trigger),
                 ('down', None), ('electron', trigger), ('down', trigger))
        start = 10
        static_starts = {}
        for index, pulse in enumerate(class_restricted_service_word(), 1):
            static_starts[f'fused_static_{index}'] = start
            start += pulse.half_quarters // 2
        self.assertEqual(start, 18)
        self.assertEqual(tuple(static_starts.values()), (10, 11, 12, 15))
        address_zero_bookings = tuple(booking._replace(start=static_starts.get(booking.event, booking.start))
                                      for booking in FUSED_ADDRESS_ZERO_EXPORT_LOOP_BOOKINGS)
        classes = {address: source + 1 for address, source in glue.items()}
        packets = {code: WirePacket(WireLabel(1, 'neutral' if code == ACTIVE_NEUTRINO else channel.protocol,
                                              code.active, code.signed_label), {0: 0.1j, 7: complex(code.signed_label)})
                   for code, channel in CHANNEL_INVENTORY.items() if code != STERILE_VACANCY}
        sterile = NeutralWirePacket(WireLabel(1, 'neutral', False, 0), {0: 0.7j, 3: -0.1})
        protocol_input = {0: ProtocolSite(packets, sterile), 1: ProtocolSite({}), 2: ProtocolSite({})}
        forward = {0: 1, 1: 2, 2: 0}
        dispatch_result = prepare_and_dispatch_protocols(protocol_input, forward, colour_exchange=(0, 2))
        dense_packets = {code: packet._replace(amplitudes={i: complex(i + 1, -code.signed_label) for i in range(8)})
                         if CHANNEL_INVENTORY[code].colour is not None else packet for code, packet in packets.items()}
        dense_input = protocol_input | {0: ProtocolSite(dense_packets, sterile)}
        dense_dispatch = prepare_and_dispatch_protocols(dense_input, forward, colour_exchange=(0, 2))
        # Only the six static-wall reads can borrow a bank in this window.
        static_read_bank = StaticReadBank('filter bank', 3)
        static_reads = dict.fromkeys(range(10, 16), static_read_bank)
        shared_packets = dict(packets)
        for tick in static_reads:
            code = protocol_cycle_schedule()[tick].channel
            fixed = fixed_static_colour_indices(tick, static_read_bank.glue_class)
            self.assertEqual(len(fixed), 4)
            shared_packets[code] = packets[code]._replace(
                amplitudes={index: complex(index + 1, -code.signed_label) for index in fixed})
        shared_input = protocol_input | {0: ProtocolSite(shared_packets, sterile)}
        shared_dispatch = prepare_and_dispatch_protocols(shared_input, forward, colour_exchange=(0, 2))
        first_code = protocol_cycle_schedule()[10].channel
        mixed_input = shared_input | {0: ProtocolSite(shared_packets | {first_code: packets[first_code]}, sterile)}
        protocol_resources = {'capture': frozenset({'packet bank', 'filter bank'}),
                              'compare': frozenset({'filter bank', 'plus ports'}),
                              'colour_read': frozenset({'filter bank', 'colour staging'}),
                              'dispatch': frozenset({'filter bank', 'colour staging', 'site arrivals'})}
        for cycle, (target, supplied) in enumerate(cases):
            with self.subTest(cycle=cycle):
                matched = cycle % 2 == 0
                tagged = FusedRouteRecord(completed, 'matched' if matched else 'bypass')
                issued, pending = export_buffer[0], (*export_buffer[1:], tagged)
                doublets = shared_doublet_read(labels)
                weak_amplitude = 1j if cycle < 2 else 0.6j
                weak_pulses = {1: ChargedCurrentPulse(2, weak_amplitude, 1, 0.25j),
                               2: ChargedCurrentPulse(0, weak_amplitude, -0.5j, 0.5)}
                static_read = doublets[0][1]
                position = position_from_doublet(1, FRESH_RECORD.position_seed,
                                                 plus=static_read.plus[0], minus=static_read.minus[0])

                def sector_step(state):
                    sector = write_sector_record(position, FRESH_RECORD.sector_seed,
                                                 colour_reference=FRESH_RECORD.colour_reference)
                    return sector, state[1]

                def weak_step(state):
                    current = shared_charged_current({i: labels[i] for i in (1, 2)}, doublets, weak_pulses)
                    return state[0], current

                tick_two = sector_step(weak_step((None, None)))
                self.assertEqual(tick_two, weak_step(sector_step((None, None))))
                sector_result, shared_current = tick_two
                address_zero_args = {
                    'address': 0, 'horizon': 43, 'quarter_ticks': 1, 'short_flip': True, 'charged_current': False,
                    'other_ticks': {'position': 1, 'sector': 1, 'record_export': 1}, 'target': 'electron',
                    'fused_address_zero': True, 'static_amplitudes': banks[0], 'reference_amplitudes': reference_bank,
                    'crossing_state': waves[0], 'export_buffer': export_buffer, 'position_doublet': doublets[0],
                    'fresh_record': FRESH_RECORD._replace(selected=completed if matched else Record(False, True)),
                }
                traces = {0: wire_schedule(labels[0], address_zero_bookings, **address_zero_args)}
                moved_flip = wire_schedule(labels[0], FUSED_ADDRESS_ZERO_SHARED_FLIP_BOOKINGS, share_fused_flip=True,
                                           **address_zero_args)
                self.assertEqual(moved_flip[-1].records, traces[0][-1].records)
                self.assertEqual(moved_flip[-1].wire, traces[0][-1].wire)
                self.assertEqual(moved_flip[-1].booking.start, 40)
                self.assertTrue(all(step.records.record_export is None for step in moved_flip[:-1]))
                sector_read = next(step.records for step in traces[0] if step.booking.event == 'sector')
                self.assertEqual(sector_result, (sector_read.sector_visit, sector_read.heavy_record))
                result = traces[0][-1].records.record_export
                self.assertEqual((result.outgoing, result.buffer), (issued, pending))
                buffer_before_export = export_buffer
                export_buffer = result.buffer
                reference_input = reference_bank
                reference_bank = traces[0][-1].records.reference_amplitudes
                reference_steps = [step for step in traces[0] if step.booking.event.startswith('fused_reference_')]
                reference_ticks = {
                    tick: pulse._replace(half_quarters=2)
                    for step, pulse in zip(reference_steps, class_restricted_service_word(), strict=True) if step.executed
                    for tick in range(step.booking.start, step.end)
                }
                self.assertEqual(set(reference_ticks), {28, 30, *range(34, 40)} if matched else set())

                def reference_quarter(bank, tick):
                    if tick in reference_ticks:
                        return apply_flip_pulse(bank, reference_ticks[tick], glue_class=3)
                    return bank

                incoming_nodes = {(address, carrier): value for address, bank in node_banks.items()
                                  for carrier, value in bank.items()}

                def handoff_step(state, *, reverse):
                    return state[0], shared_carrier_handoff(state[1], node_routes, reverse=reverse)

                ref_state, node_state = reference_input, incoming_nodes
                for tick, reverse in ((28, False), (30, True)):
                    moved = handoff_step((ref_state, node_state), reverse=reverse)
                    reference_then_handoff = handoff_step((reference_quarter(ref_state, tick), node_state),
                                                           reverse=reverse)
                    handoff_then_reference = reference_quarter(moved[0], tick), moved[1]
                    self.assertEqual(handoff_then_reference, reference_then_handoff)
                    ref_state, node_state = handoff_then_reference
                    if not reverse:
                        shared_entry = node_state
                shared_exit = node_state
                self.assertEqual(shared_exit, incoming_nodes)
                requests = {address: ReferenceRenewal(seed, receiver, {LIVE_CARRIERS[0]: cycle + address})
                            for address, receiver in receivers.items()}
                renewed = shared_reference_renewal(requests)

                for address, destination in ((1, 0), (2, 1)):
                    bookings = tuple(booking for booking in SHARED_NONZERO_BOOKINGS
                                     if address == 2 or booking.event not in ADDRESS_TWO_ONLY)
                    traces[address] = wire_schedule(
                        labels[address], bookings, address=address, horizon=43, quarter_ticks=1, short_flip=True,
                        charged_current=True, other_ticks=dict.fromkeys((b.event for b in bookings), 1), target=target,
                        compact_gapped=True, serial_swap=True, class_restricted_static=True,
                        static_amplitudes=banks[address], crossing_state=waves[address], offset_trigger=supplied,
                        charged_current_pulse=weak_pulses[address],
                        reference_node=ReferenceNodeHandoff(node_banks[address], node_routes[address]),
                        reference_renewal=requests[address],
                    )
                    previous_receiver = receivers[address]
                    end = traces[address][-1].records
                    self.assertEqual(end.doublet, doublets[address])
                    self.assertEqual(end.charged_current, shared_current[address])
                    self.assertEqual(shared_current[address].daughter.protocol, 'down' if address == 1 else 'neutral')
                    entered = next(step.records.node_bank for step in traces[address] if step.booking.event == 'node_enter')
                    self.assertEqual(entered, CarrierBank(destination + 1, {
                        carrier: value for (tag, carrier), value in shared_entry.items() if tag == address
                    }))
                    self.assertEqual(end.node_bank, CarrierBank(glue[address] + 1, node_banks[address]))
                    self.assertEqual(end.renewed_reference, renewed[address])
                    self.assertEqual(end.renewed_reference.outgoing.record,
                                     {mode: value for mode, value in previous_receiver.items() if mode in RECORD_CARRIERS})
                    restored_window, restored_boundary = undo_open_reference_flow_tick(
                        (renewed[address].receiver,), renewed[address].outgoing, coupling_site=0,
                    )
                    self.assertEqual(restored_window, (previous_receiver,))
                    self.assertEqual(restored_boundary, BoundaryStreams(requests[address].incoming_live,
                                                                        root_reference_preparation(seed)))
                    node_banks[address] = {carrier: value for (tag, carrier), value in shared_exit.items() if tag == address}
                    receivers[address] = renewed[address].receiver

                tagged_input = {(address, point): amp for address in (1, 2) for point, amp in waves[address].items()}
                shared_forward = shared_serial_swap_state(tagged_input)
                for address in (1, 2):
                    crossing = next(step for step in traces[address] if step.booking.event == 'gapped_crossing')
                    carried = {point: amp for (tag, point), amp in shared_forward.items() if tag == address}
                    self.assertEqual(carried, crossing.records.crossing_state)
                self.assertEqual(shared_serial_swap_state(shared_forward, reverse=True), tagged_input)

                return_roots = tuple(reversed(tuple(root for pair in parallel_swap_roots() for root in pair)))

                def export_step(state):
                    return record_transport_tick(tagged, buffer_before_export), state[1]

                def return_quarter_step(state, root):
                    incoming = state[1]
                    partners = {(address, point): (address, reflect_pair(point, root))
                                for address, point in incoming}
                    partners.update({partner: mode for mode, partner in tuple(partners.items())})
                    updated = {mode: root_pulse((incoming.get(mode, 0), incoming.get(partner, 0)), -1j)[0]
                               for mode, partner in partners.items()}
                    return state[0], {mode: amp for mode, amp in updated.items() if amp != 0}

                returned = shared_forward
                for tick in range(34, 40):
                    root = return_roots[(tick - 34) // 2]
                    moved = return_quarter_step((ref_state, returned), root)
                    return_then_reference = reference_quarter(moved[0], tick), moved[1]
                    reference_then_return = return_quarter_step((reference_quarter(ref_state, tick), returned), root)
                    self.assertEqual(return_then_reference, reference_then_return)
                    ref_state, returned = return_then_reference
                self.assertEqual(ref_state, reference_bank)
                restored_reference = (static_flip(ref_state, glue_class=3, short_flip=True, inverse=True)
                                      if matched else ref_state)
                self.assertEqual(restored_reference, {carrier: reference_input.get(carrier, 0)
                                                     for carrier in restored_reference})

                before_last_pulse = returned
                at_forty = (None, before_last_pulse)
                after_forty = export_step(return_quarter_step(at_forty, return_roots[-1]))
                self.assertEqual(after_forty, return_quarter_step(export_step(at_forty), return_roots[-1]))
                shift, restored_wires = return_quarter_step(after_forty, return_roots[-1])
                self.assertEqual(shift, (issued, pending))
                self.assertEqual(undo_record_transport_tick(*shift), (tagged, buffer_before_export))
                self.assertEqual(restored_wires, tagged_input)

                tagged_banks = {(address, carrier): amp for address, bank in banks.items() for carrier, amp in bank.items()}
                shared_classes = classes.copy()
                early_reads = {}
                early_wires = {}
                for address, trace in (traces | {0: moved_flip}).items():
                    early = [step for step in trace if step.end <= 10][-1]
                    early_reads[address] = early.records
                    early_wires[address] = early.wire
                    static_steps = [step for step in trace if 10 <= step.booking.start < 18]
                    self.assertEqual({tick for step in static_steps for tick in range(step.booking.start, step.end)},
                                     set(range(10, 18)))
                    for step in static_steps:
                        self.assertFalse(step.wire.active)
                        self.assertEqual(_wall_class(step.wire.generation, step.wire.active), classes[address])
                self.assertEqual(read_service_owner(1, early_wires, early_reads), 2)
                self.assertEqual(read_service_owner(3, early_wires, early_reads), 0)
                selected = address_zero_args['fresh_record'].selected
                self.assertEqual(record_gated_service_owner(1, early_wires, early_reads, selected), 2)
                self.assertEqual(record_gated_service_owner(3, early_wires, early_reads, selected), 0 if matched else None)
                if matched:
                    tagged_banks.update({(3, carrier): amp for carrier, amp in reference_input.items()})
                    shared_classes[3] = 3
                after_static = shared_class_restricted_flip(tagged_banks, glue_classes=shared_classes)
                for address, trace in traces.items():
                    carried = {carrier: amp for (tag, carrier), amp in after_static.items() if tag == address}
                    self.assertEqual(carried, trace[-1].records.static_amplitudes)
                carried_reference = {carrier: amp for (tag, carrier), amp in after_static.items() if tag == 3}
                self.assertEqual(moved_flip[-1].records.reference_amplitudes,
                                 carried_reference if matched else reference_input)
                restored = shared_class_restricted_flip(after_static, glue_classes=shared_classes, inverse=True)
                self.assertEqual(restored, {mode: tagged_banks.get(mode, 0) for mode in after_static})

                activity = {}
                for address, trace in traces.items():
                    end = trace[-1]
                    self.assertEqual((end.wire, end.records.crossing_state), (labels[address], waves[address]))
                    self.assertEqual(end.records.offset is not None,
                                     address == 2 and target == 'electron' and supplied is not None)
                    labels[address] = end.wire
                    banks[address] = end.records.static_amplitudes
                    waves[address] = end.records.crossing_state
                    activity[address] = {tick: step.booking.event for step in trace if step.executed
                                         for tick in range(step.booking.start, step.end)}
                    self.assertTrue(SHARED_IDLE_PHASES.isdisjoint(activity[address]))
                demand = sum(map(len, activity.values()))
                self.assertEqual(demand, 80 if matched else 72)
                contended = {tick for tick in range(43) if sum(tick in lane for lane in activity.values()) > 1}
                self.assertEqual(len(contended), 29)
                root_claims = [(tick, service) for address in (1, 2) for tick, service in swap_services.items()
                               if activity[address][tick] == ('gapped_crossing' if service.sector == 0 else 'gapped_return')]
                self.assertEqual(len(root_claims), 16)
                self.assertEqual(len(set(root_claims)), 8)
                shared_jobs = {
                    tick: {(None if lane[tick] in ('gapped_crossing', 'gapped_return') else address,
                            lane[tick]) for address, lane in activity.items() if tick in lane}
                    for tick in range(43)
                }
                self.assertEqual(sum(map(len, shared_jobs.values())), 64 if matched else 56)
                for tick in range(10, 18):
                    self.assertEqual(len(shared_jobs[tick]), 3)
                    self.assertTrue(activity[0][tick].startswith('fused_static_'))
                    self.assertEqual((activity[1][tick], activity[2][tick]), ('static_flip', 'static_flip'))
                    shared_jobs[tick] = {(None, 'static_flip')}
                self.assertEqual(sum(map(len, shared_jobs.values())), 48 if matched else 40)
                for tick, event in ((28, 'node_enter'), (30, 'node_leave'), (32, 'reference_renewal')):
                    self.assertTrue({(1, event), (2, event)} <= shared_jobs[tick])
                    shared_jobs[tick].difference_update({(1, event), (2, event)})
                    shared_jobs[tick].add((None, event))
                self.assertEqual(sum(map(len, shared_jobs.values())), 45 if matched else 37)
                self.assertEqual(shared_jobs[0], {(0, 'position'), (1, 'doublet'), (2, 'doublet')})
                self.assertEqual(shared_jobs[2], {(0, 'sector'), (1, 'charged_current'), (2, 'charged_current')})
                shared_jobs[0] = {(None, 'doublet')}
                shared_jobs[2] = {(0, 'sector'), (None, 'charged_current')}
                self.assertEqual(sum(map(len, shared_jobs.values())), 42 if matched else 34)
                remaining = {tick for tick, jobs in shared_jobs.items() if len(jobs) > 1}
                expected = {2, 40}
                if matched:
                    expected.update({28, 30, *range(34, 40)})
                self.assertEqual(remaining, expected)
                self.assertEqual(shared_jobs[40], {(0, 'record_export'), (None, 'gapped_return')})
                shared_jobs[2] = {(None, 'sector_and_current')}
                shared_jobs[40] = {(None, 'export_and_return')}
                self.assertEqual(sum(map(len, shared_jobs.values())), 40 if matched else 32)
                self.assertEqual({tick for tick, jobs in shared_jobs.items() if jobs}, set(range(43)) - SHARED_IDLE_PHASES)
                remaining = {tick for tick, jobs in shared_jobs.items() if len(jobs) > 1}
                self.assertEqual(remaining, expected - {2, 40})
                self.assertEqual(remaining, set(reference_ticks))
                moved_activity = {tick for step in moved_flip if step.executed
                                  for tick in range(step.booking.start, step.end)}
                self.assertEqual(moved_activity, set(activity[0]) - reference_ticks.keys())
                moved_jobs = {tick: jobs - {(0, activity[0][tick])} if tick in reference_ticks else jobs
                              for tick, jobs in shared_jobs.items()}
                self.assertTrue(all(len(jobs) <= 1 for jobs in moved_jobs.values()))
                self.assertEqual(sum(map(len, moved_jobs.values())), 32)
                self.assertEqual({tick for tick, jobs in moved_jobs.items() if not jobs}, SHARED_IDLE_PHASES)

                # Publish the three existing wire traces at their booked ends
                # while the real protocol operations execute on a separate bank.
                wire_labels = three_address_label_tables()[0 if matched else 1]
                wire_resources = {
                    'doublet': {'wire readouts'}, 'sector_and_current': {'wire records', 'weak ports'},
                    'match_first': {'wire readouts'}, 'match_second': {'wire readouts'}, 'offset': {'wall matrix'},
                    'static_flip': {'wire static banks', 'wire reference bank'}, 'gapped_crossing': {'wire crossings'},
                    'node_enter': {'wire node banks'}, 'node_leave': {'wire node banks'},
                    'reference_renewal': {'wire receiver', 'wire boundary'}, 'gapped_return': {'wire crossings'},
                    'export_and_return': {'wire FIFO', 'wire crossings'},
                }
                wire_work = {tick: WireService(wire_labels[tick], next(iter(jobs))[1],
                                             frozenset(wire_resources[next(iter(jobs))[1]]))
                             for tick, jobs in moved_jobs.items() if jobs}
                colliding = wire_work | {10: wire_work[10]._replace(registers=frozenset({'filter bank'}))}
                with self.assertRaisesRegex(ValueError, 'share a register at tick 10'):
                    book_shared_protocol_cycle(colliding, protocol_resources)

                observed_wire = {}
                observed_ticks = set()
                active_traces = traces | {0: moved_flip}

                def advance_wire(slot):
                    observed_ticks.add(slot.tick)
                    for address, trace in active_traces.items():
                        for step in trace:
                            if step.end == slot.tick + 1:
                                observed_wire[address] = step

                combined, schedule = run_shared_protocol_cycle(
                    protocol_input, forward, colour_exchange=(0, 2), wires=wire_work,
                    protocol_registers=protocol_resources, advance_wire=advance_wire, available_static_bank=static_read_bank,
                )
                self.assertEqual(combined, dispatch_result)
                self.assertFalse(any(slot.fixed_colour_indices is not None for slot in schedule))
                self.assertEqual(undo_prepared_protocol_dispatch(combined, forward, colour_exchange=(0, 2)), protocol_input)
                mixed, mixed_schedule = run_shared_protocol_cycle(
                    mixed_input, forward, colour_exchange=(0, 2), wires=wire_work,
                    protocol_registers=protocol_resources, advance_wire=advance_wire, available_static_bank=static_read_bank,
                )
                self.assertEqual({slot.tick for slot in mixed_schedule if slot.fixed_colour_indices is not None}, set(range(11, 16)))
                self.assertEqual({slot.tick for slot in mixed_schedule if slot.label is None}, SHARED_IDLE_PHASES)
                self.assertEqual(sum(slot.wire is not None for slot in mixed_schedule), 32)
                self.assertTrue(all(len(ports) == 4 for banks_ in mixed.plus_ports.values() for ports in banks_.values()))
                self.assertEqual(undo_prepared_protocol_dispatch(mixed, forward, colour_exchange=(0, 2)), mixed_input)
                shared_wire_work = wire_work | {
                    tick: wire_work[tick]._replace(registers=wire_work[tick].registers | {static_read_bank.register})
                    for tick in static_reads
                }
                with self.assertRaisesRegex(ValueError, 'root-moved mode at tick 10'):
                    run_shared_protocol_cycle(
                        protocol_input, forward, colour_exchange=(0, 2), wires=shared_wire_work,
                        protocol_registers=protocol_resources, advance_wire=lambda _: self.fail('Started an invalid booking'),
                        static_reads=static_reads,
                    )
                with self.assertRaisesRegex(ValueError, 'compatible static-wall colour read bank'):
                    book_shared_protocol_cycle(
                        shared_wire_work | {16: colliding[10]._replace(label=wire_work[16].label)},
                        protocol_resources, static_reads=static_reads | {16: static_read_bank},
                    )
                observed_wire.clear()
                observed_ticks.clear()
                combined, schedule = run_shared_protocol_cycle(
                    shared_input, forward, colour_exchange=(0, 2), wires=wire_work,
                    protocol_registers=protocol_resources, advance_wire=advance_wire, available_static_bank=static_read_bank,
                )
                self.assertEqual(combined, shared_dispatch)
                self.assertEqual({slot.tick for slot in schedule if slot.fixed_colour_indices is not None}, set(static_reads))
                # Let the wire own the amplitude factor throughout the flip.
                # The protocol reads only the label factor and stages source tags.
                label_resources = protocol_resources | {'colour_read': COLOUR_LABEL_READ_REGISTERS}
                label_wire_work = wire_work | {
                    tick: wire_work[tick]._replace(registers=wire_work[tick].registers | {'filter bank'})
                    for tick in range(10, 18)
                }
                collision = label_wire_work | {10: label_wire_work[10]._replace(
                    registers=label_wire_work[10].registers | {'channel labels'})}
                with self.assertRaisesRegex(ValueError, 'share a register at tick 10'):
                    book_shared_protocol_cycle(collision, label_resources)
                with self.assertRaisesRegex(ValueError, 'independent colour-label access'):
                    book_shared_protocol_cycle(wire_work, protocol_resources, colour_read_service=True)
                observed_wire.clear()
                observed_ticks.clear()
                combined, schedule = run_shared_protocol_cycle(
                    dense_input, forward, colour_exchange=(0, 2), wires=label_wire_work,
                    protocol_registers=label_resources, advance_wire=advance_wire, colour_read_service=True,
                )
                self.assertEqual(combined, dense_dispatch)
                self.assertEqual({slot.tick for slot in schedule
                                  if slot.wire and slot.wire.operation == 'static_flip'
                                  and 'filter bank' in slot.wire.registers and slot.protocol.operation == 'colour_read'},
                                 set(range(10, 18)))
                self.assertFalse(any(slot.fixed_colour_indices is not None for slot in schedule))
                self.assertEqual({slot.tick for slot in schedule if slot.service_operation == 'colour_read'},
                                 set(range(10, 18)))
                self.assertEqual(sum(slot.service_operation is not None for slot in schedule), 32)
                self.assertTrue(all(slot.service_operation is None for slot in schedule if slot.tick in SHARED_IDLE_PHASES))
                self.assertEqual(observed_ticks, set(wire_labels))
                self.assertEqual(observed_wire, {address: trace[-1] for address, trace in active_traces.items()})
                self.assertEqual({slot.tick for slot in schedule if slot.label is None}, SHARED_IDLE_PHASES)
                self.assertEqual({slot.label for slot in schedule if slot.label is not None}, set(wire_labels.values()))
                self.assertEqual(sum(slot.wire is not None for slot in schedule), 32)
                self.assertEqual(sum(slot.wire is not None for slot in schedule)
                                 + sum(slot.protocol.service is not None for slot in schedule), 64)
                self.assertEqual([schedule[tick].protocol.stage for tick in (2, 4, 6, 8)], [4, 3, 2, 1])
                self.assertTrue(all(len(ports) == 4 for banks_ in combined.plus_ports.values() for ports in banks_.values()))

                wire_output = {address: step.records for address, step in observed_wire.items()}
                combined_banks = {(address, carrier): amp for address, recorded in wire_output.items()
                                  for carrier, amp in recorded.static_amplitudes.items()}
                if matched:
                    combined_banks.update({(3, carrier): amp for carrier, amp in wire_output[0].reference_amplitudes.items()})
                self.assertEqual(shared_class_restricted_flip(combined_banks, glue_classes=shared_classes, inverse=True),
                                 {mode: tagged_banks.get(mode, 0) for mode in combined_banks})
                exported = wire_output[0].record_export
                self.assertEqual(undo_record_transport_tick(*exported), (tagged, buffer_before_export))
                for address, pulse in weak_pulses.items():
                    charged = wire_output[address].charged_current
                    parent, final = rotate_flavor_amplitudes({0: charged.parent_amplitude}, {0: charged.final_amplitude},
                                                             -pulse.mixing_amplitude)
                    if cycle < 2:
                        self.assertEqual((parent[0], final[0]), (pulse.parent_amplitude, pulse.final_amplitude))
                    else:
                        self.assertAlmostEqual(parent[0], pulse.parent_amplitude, places=14)
                        self.assertAlmostEqual(final[0], pulse.final_amplitude, places=14)
                self.assertEqual(undo_prepared_protocol_dispatch(combined, forward, colour_exchange=(0, 2)), dense_input)
                for tick in reference_ticks:
                    other = {28: 'node_enter', 30: 'node_leave'}.get(tick, 'gapped_return')
                    self.assertEqual(shared_jobs[tick], {(0, activity[0][tick]), (None, other)})
                    shared_jobs[tick] = {(None, f'{other}_and_reference')}
                self.assertEqual(sum(map(len, shared_jobs.values())), 32)
                self.assertEqual({tick for tick, jobs in shared_jobs.items() if not jobs}, SHARED_IDLE_PHASES)
                self.assertTrue(all(len(jobs) <= 1 for jobs in shared_jobs.values()))

    def test_colour_read_registration_and_phase_root_on_separate_factors(self) -> None:
        schedule = protocol_cycle_schedule()
        for glue in (1, 3):
            carriers = tuple(tuple(value + 2 for value in carrier_frame(glue - 1, i)) for i in range(8))
            tick = 10
            for pulse in class_restricted_service_word():
                quarter = pulse._replace(half_quarters=2)
                for _ in range(pulse.half_quarters // 2):
                    code = schedule[tick].channel
                    labels = {0: frozenset({code}), 1: frozenset()}
                    for index, carrier in enumerate(carriers):
                        bank = dict.fromkeys(carriers, 0j) | {carrier: 1}
                        refresh = (carrier, frozenset())

                        def read(state):
                            amp, staged = state
                            return amp, toggle_colour_read(staged, labels, code)

                        def rotate(state, *, inverse=False):
                            amp, staged = state
                            return apply_flip_pulse(amp, quarter, glue_class=glue, inverse=inverse), staged

                        start = (bank, refresh[1])
                        end = read(rotate(start))
                        self.assertEqual(end, rotate(read(start)))
                        self.assertEqual(end[1], {0})
                        self.assertEqual(rotate(read(end), inverse=True), start)

                        # Count typed landings only if those steps are exposed.
                        # The label-only service has one changed record landing.
                        read_step = ('colour_read', read(refresh))
                        root_steps = [('phase_root', (target, refresh[1]))
                                      for target, amplitude in end[0].items() if amplitude]
                        exposed_events = {step for step in (read_step, *root_steps) if step[1] != refresh}
                        fixed = index in fixed_static_colour_indices(tick, glue)
                        self.assertEqual(len(exposed_events), 1 if fixed else 2)
                    self.assertEqual(toggle_colour_read(frozenset(), {1: frozenset()}, code), frozenset())
                    tick += 1

    def test_no_root_preserving_relabeling_moves_a_carrier_into_fixed_modes(self) -> None:
        indices = tuple(range(8))
        relabelings = tuple(permutations(indices))
        for glue in (1, 3):
            carriers = tuple(tuple(value + 2 for value in carrier_frame(glue - 1, i)) for i in indices)
            tick = 10
            for pulse in class_restricted_service_word():
                reflection = pulse._replace(half_quarters=4)
                reflected = []
                for carrier in carriers:
                    result = apply_flip_pulse({carrier: 1}, reflection, glue_class=glue)
                    moved, = (mode for mode, value in result.items() if value == 1)
                    reflected.append(carriers.index(moved))
                fixed = fixed_static_colour_indices(tick, glue)
                self.assertEqual(fixed, {i for i in indices if reflected[i] == i})
                self.assertEqual(len(fixed), 4)
                # The two exchanged pairs contribute two symmetric and two
                # antisymmetric modes, even if coherent basis changes are allowed.
                pairs = {(i, reflected[i]) for i in indices if i < reflected[i]}
                self.assertEqual(len(pairs), 2)
                admissible = [perm for perm in relabelings
                              if all(perm[reflected[i]] == reflected[perm[i]] for i in indices)]
                self.assertEqual(len(admissible), 192)
                self.assertTrue(all({perm[i] for i in fixed} == fixed for perm in admissible))
                tick += pulse.half_quarters // 2

    def test_static_flip_leaves_fixed_colour_projection_unchanged(self) -> None:
        for glue in (1, 3):
            carriers = tuple(tuple(value + 2 for value in carrier_frame(glue - 1, i)) for i in range(8))
            bank = {carrier: complex(i + 1, -i) for i, carrier in enumerate(carriers)}
            self.assertFalse(fixed_static_colour_indices(10, glue) & fixed_static_colour_indices(11, glue))
            tick = 10
            for pulse in class_restricted_service_word():
                quarter = pulse._replace(half_quarters=2)
                for _ in range(pulse.half_quarters // 2):
                    fixed = {carriers[i] for i in fixed_static_colour_indices(tick, glue)}
                    self.assertEqual(len(fixed), 4)
                    advanced = apply_flip_pulse(bank, quarter, glue_class=glue)
                    self.assertEqual({mode: advanced[mode] for mode in fixed}, {mode: bank[mode] for mode in fixed})
                    self.assertNotEqual(advanced, bank)
                    bank = advanced
                    tick += 1
            self.assertEqual(tick, 18)

    def test_fused_address_zero_cancels_the_crossing_across_record_export(self) -> None:
        settings = {
            'address': 0, 'horizon': 43, 'quarter_ticks': 1, 'short_flip': True, 'charged_current': False,
            'other_ticks': {'position': 1, 'sector': 1, 'record_export': 1}, 'target': 'electron',
            'fused_address_zero': True,
        }
        label = WireLabel(1, 'electron', False, 3)
        bank = {tuple(x + 2 for x in carrier_frame(2, i)): value for i, value in ((0, 1 + 2j), (3, -0.5j))}
        channel = carrier_frame(2, 1)
        wave = {carrier_frame(2, i) + channel: complex(i + 1, -i) for i in range(8)}
        completed = Record(True, True)
        original_buffer = (Record(False, False), Record(True, False))
        for matched in (False, True):
            with self.subTest(matched=matched):
                request = FRESH_RECORD._replace(selected=completed if matched else Record(False, True))
                args = {
                    'fresh_record': request, 'static_amplitudes': bank, 'reference_amplitudes': bank,
                    'crossing_state': wave, 'export_buffer': original_buffer,
                }
                literal = wire_schedule(label, FUSED_ADDRESS_ZERO_BOOKINGS, **args, **settings)[-1].records
                transfer = literal.record_export
                recovered, old_buffer = undo_record_transport_tick(transfer.outgoing, transfer.buffer)
                self.assertEqual((recovered, old_buffer), (completed, original_buffer))
                # The inverse follows the same record even when the FIFO
                # delivers an older item at its outgoing port.
                returned = literal.crossing_state
                for root in reversed(fused_address_zero_word(1, matched=recovered == request.selected)):
                    returned = {reflect_pair(point, root): amp for point, amp in returned.items()}
                self.assertEqual(returned, wave)

                incoming = label
                tagged_record = FusedRouteRecord(completed, 'matched' if matched else 'bypass')
                for cycle in range(3):
                    trace = wire_schedule(incoming, FUSED_ADDRESS_ZERO_EXPORT_LOOP_BOOKINGS, **args, **settings)
                    before, exported = trace[-2:]
                    busy = [i for step in trace if step.executed for i in range(step.booking.start, step.end)]
                    self.assertEqual(len(busy), len(set(busy)))
                    self.assertEqual(len(busy), 19 if matched else 11)
                    self.assertTrue(SHARED_IDLE_PHASES.isdisjoint(busy))
                    self.assertFalse(any(step.booking.registered or step.booking.event.startswith(
                        ('fused_crossing_', 'fused_return_')) for step in trace))
                    self.assertEqual(before.end, exported.booking.start)
                    self.assertEqual(exported.booking.start, 40)
                    self.assertEqual(exported.wire, label)
                    state = exported.records
                    self.assertEqual(state.crossing_state, returned)
                    current, prior = undo_record_transport_tick(state.record_export.outgoing, state.record_export.buffer)
                    self.assertEqual((current, prior), (tagged_record, args['export_buffer']))
                    expected_outgoing = original_buffer[cycle] if cycle < len(original_buffer) else tagged_record
                    self.assertEqual(state.record_export.outgoing, expected_outgoing)
                    expected_reference = (static_flip(args['reference_amplitudes'], glue_class=3, short_flip=True)
                                          if matched else args['reference_amplitudes'])
                    self.assertEqual(state.reference_amplitudes, expected_reference)
                    restored_static = static_flip(state.static_amplitudes, glue_class=3, short_flip=True, inverse=True)
                    self.assertEqual(restored_static, {carrier: args['static_amplitudes'].get(carrier, 0)
                                                      for carrier in restored_static})
                    if matched:
                        restored = static_flip(state.reference_amplitudes, glue_class=3, short_flip=True, inverse=True)
                        self.assertEqual(restored, {carrier: args['reference_amplitudes'].get(carrier, 0)
                                                    for carrier in restored})
                    incoming = exported.wire
                    args.update(static_amplitudes=state.static_amplitudes, reference_amplitudes=state.reference_amplitudes,
                                crossing_state=state.crossing_state, export_buffer=state.record_export.buffer)

    def test_fused_address_zero_carries_the_bypass_wire_into_a_second_cycle(self) -> None:
        settings = {
            'address': 0, 'horizon': 43, 'quarter_ticks': 1, 'short_flip': True, 'charged_current': False,
            'other_ticks': {'position': 1, 'sector': 1, 'record_export': 1}, 'target': 'electron',
            'fused_address_zero': True,
        }
        label = WireLabel(1, 'electron', False, 3)
        bank = {tuple(x + 2 for x in carrier_frame(2, 3)): 1 + 2j}
        channel = carrier_frame(2, 1)
        basis = [carrier_frame(2, i) + channel for i in range(8)]
        wave = {point: complex(i + 1, -i) for i, point in enumerate(basis)}
        bypass = FRESH_RECORD._replace(selected=Record(False, True))
        for record_input, active in ((FRESH_RECORD, True), (bypass, False)):
            with self.subTest(direct_feed=record_input.selected):
                first = wire_schedule(label, FUSED_ADDRESS_ZERO_BOOKINGS, fresh_record=record_input,
                                      static_amplitudes=bank, reference_amplitudes=bank, crossing_state=wave, **settings)
                self.assertEqual((first[-1].wire.generation, first[-1].wire.active), (0, active))
                with self.assertRaisesRegex(ValueError, 'generation-one static wire'):
                    wire_schedule(first[-1].wire, FUSED_ADDRESS_ZERO_BOOKINGS, fresh_record=record_input,
                                  static_amplitudes=bank, reference_amplitudes=bank,
                                  crossing_state=first[-1].records.crossing_state, **settings)

        bookings = FUSED_ADDRESS_ZERO_BYPASS_LOOP_BOOKINGS
        first = wire_schedule(label, bookings, fresh_record=bypass, static_amplitudes=bank,
                              reference_amplitudes=bank, crossing_state=wave, **settings)
        first_end = first[-1]
        second = wire_schedule(first_end.wire, bookings, fresh_record=bypass,
                               static_amplitudes=first_end.records.static_amplitudes,
                               reference_amplitudes=first_end.records.reference_amplitudes,
                               crossing_state=first_end.records.crossing_state, **settings)
        for trace in (first, second):
            occupied = [tick for step in trace if step.executed for tick in range(step.booking.start, step.end)]
            self.assertEqual(len(occupied), len(set(occupied)))
            self.assertEqual(len(occupied), 27)
            self.assertTrue(SHARED_IDLE_PHASES.isdisjoint(occupied))
            self.assertEqual(trace[-1].end, 42)
            exported = next(step for step in trace if step.booking.event == 'record_export')
            self.assertEqual(exported.booking.start, 28)
            self.assertEqual(exported.records.record_export.outgoing, Record(True, True))
            self.assertEqual(exported.wire, glued_crossing(gapped_crossing(label)))
            self.assertEqual(trace[-1].wire, label)
            self.assertEqual(trace[-1].records.crossing_state, wave)
            self.assertEqual(trace[-1].records.reference_amplitudes, bank)

        with self.assertRaisesRegex(ValueError, 'requires a nonmatching record'):
            wire_schedule(label, bookings, fresh_record=FRESH_RECORD, static_amplitudes=bank,
                          reference_amplitudes=bank, crossing_state=wave, **settings)

        matched_endpoints = basis
        for root in fused_address_zero_word(1, matched=True):
            matched_endpoints = [reflect_pair(point, root) for point in matched_endpoints]
        # Each fixed reflection can displace points along only one direction.
        return_rank = np.linalg.matrix_rank(np.array(basis) - np.array(matched_endpoints))
        self.assertEqual(return_rank, 5)
        self.assertGreater(29 + 2 * return_rank, 43 - len(SHARED_IDLE_PHASES))

    def test_fused_address_zero_matches_both_serial_branches_on_the_shared_clock(self) -> None:
        settings = {
            'address': 0, 'horizon': 43, 'quarter_ticks': 1, 'short_flip': True, 'charged_current': False,
            'other_ticks': {'position': 1, 'sector': 1, 'record_export': 1}, 'target': 'electron',
            'fused_address_zero': True,
        }
        bookings = FUSED_ADDRESS_ZERO_BOOKINGS
        bank = {tuple(x + 2 for x in carrier_frame(2, i)): value for i, value in ((0, 1 + 2j), (3, -0.5j))}
        flipped_bank = static_flip(bank, glue_class=3, short_flip=True)
        cases = (('neutral', Record(True, False)), ('electron', Record(True, True)),
                 ('up', Record(False, False)), ('down', Record(False, True)))
        for index, (protocol, completed) in enumerate(cases):
            channel = carrier_frame(2, index)
            wave = {carrier_frame(2, i) + channel: complex(i + 1, -i) for i in range(8)}
            for matched in (False, True):
                with self.subTest(protocol=protocol, matched=matched):
                    selected = completed if matched else completed._replace(position=not completed.position)
                    label = WireLabel(1, protocol, False, 3)
                    trace = wire_schedule(
                        label, bookings, fresh_record=FRESH_RECORD._replace(selected=selected),
                        static_amplitudes=bank, reference_amplitudes=bank, crossing_state=wave, **settings,
                    )
                    reserved = [tick for step in trace for tick in range(step.booking.start, step.end)]
                    self.assertEqual(len(reserved), len(set(reserved)))
                    self.assertTrue(SHARED_IDLE_PHASES.isdisjoint(reserved))
                    self.assertEqual(sum(step.end - step.booking.start for step in trace if step.executed),
                                     29 if matched else 19)
                    before_export, exported = trace[-2:]
                    self.assertEqual(before_export.records.static_amplitudes, flipped_bank)
                    self.assertEqual(before_export.records.reference_amplitudes, flipped_bank if matched else bank)
                    self.assertEqual(before_export.records.heavy_record, completed)
                    outgoing = gapped_crossing(label)
                    if not matched:
                        outgoing = glued_crossing(outgoing)
                    self.assertEqual(before_export.wire, outgoing)
                    glue = 2 if matched else 1
                    expected = {}
                    for i, value in enumerate(wave.values()):
                        carrier = carrier_frame(glue, (i + 4) % 8)
                        tag = carrier_frame(glue, index)
                        expected[tag + carrier if matched else carrier + tag] = value
                    crossed = before_export.records.crossing_state
                    self.assertEqual(crossed, expected)
                    for root in reversed(fused_address_zero_word(index, matched=matched)):
                        crossed = {reflect_pair(point, root): amp for point, amp in crossed.items()}
                    self.assertEqual(crossed, wave)
                    self.assertTrue(all(step.records.record_export is None for step in trace[:-1]))
                    self.assertEqual(before_export.end, exported.booking.start)
                    self.assertEqual(exported.records.record_export.outgoing, completed)

        early = bookings[:-1] + (bookings[-1]._replace(start=39),)
        with self.assertRaisesRegex(ValueError, 'fused_reference_4 must finish before record_export'):
            validate_wire_schedule(early, **{k: v for k, v in settings.items() if k != 'target'})

    def test_address_zero_short_reference_word_keeps_record_control_and_export_order(self) -> None:
        bookings = (
            Booking('position', 0, 'recorded'), Booking('sector', 1, 'recorded'),
            Booking('static_flip', 2, 'carrier'), Booking('gapped_crossing', 10, 'carrier'),
            Booking('reference_flip', 22, 'recorded'), Booking('glued_crossing', 30, 'recorded'),
            Booking('record_export', 42, 'recorded'),
        )
        bank = {tuple(x + 2 for x in carrier_frame(2, i)): amplitude
                for i, amplitude in ((0, 1 + 2j), (3, -0.5j))}
        settings = {
            'address': 0, 'horizon': 43, 'quarter_ticks': 1, 'short_flip': True, 'charged_current': False,
            'other_ticks': {'position': 1, 'sector': 1, 'record_export': 1}, 'target': 'electron',
            'static_amplitudes': bank, 'reference_amplitudes': bank,
            'class_restricted_static': True, 'class_restricted_reference': True,
        }
        label = WireLabel(1, 'electron', False, 3)
        completed = Record(True, True)
        for selected in (completed, Record(False, True)):
            with self.subTest(selected=selected):
                trace = wire_schedule(label, bookings, fresh_record=FRESH_RECORD._replace(selected=selected), **settings)
                gapped, reference, glued, exported = trace[-4:]
                self.assertEqual(reference.end - reference.booking.start, 8)
                self.assertTrue(gapped.wire.active)
                self.assertEqual(reference.wire.active, selected != completed)
                expected_bank = static_flip(bank, glue_class=3, short_flip=True) if selected == completed else bank
                self.assertEqual(reference.records.reference_amplitudes, expected_bank)
                self.assertEqual(glued.records.heavy_record, completed)
                self.assertEqual(glued.wire, glued_crossing(reference.wire))
                self.assertTrue(all(step.records.record_export is None for step in trace[:-1]))
                self.assertLessEqual(reference.end, exported.booking.start)
                self.assertEqual(glued.end, exported.booking.start)
                self.assertEqual(exported.records.record_export.outgoing, completed)
                self.assertEqual(sum(step.end - step.booking.start for step in trace), 43)

        # Crossing before the reference flip leaves the matching branch on spinor carriers.
        spinor_bookings = bookings[:4] + (bookings[5]._replace(start=22), bookings[4]._replace(start=34), bookings[6])
        with self.assertRaisesRegex(ValueError, 'vector or conjugate-spinor'):
            wire_schedule(label, spinor_bookings, fresh_record=FRESH_RECORD, **settings)

    def test_class_restricted_static_word_matches_all_supported_basis_states(self) -> None:
        for glue in (1, 3):
            for source in GLUE_CLASS_CARRIERS[glue]:
                seed = {source: 1}
                result = static_flip(seed, glue_class=glue, short_flip=True, class_restricted=True)
                self.assertEqual(result, static_flip(seed, glue_class=glue, short_flip=True))
                restored = static_flip(result, glue_class=glue, short_flip=True, inverse=True, class_restricted=True)
                self.assertEqual(restored, {carrier: seed.get(carrier, 0) for carrier in result})
        with self.assertRaisesRegex(ValueError, 'vector or conjugate-spinor'):
            static_flip({}, glue_class=2, short_flip=True, class_restricted=True)

    def test_address_two_fits_eleven_idle_slots_with_all_pulses_serial(self) -> None:
        bookings = BOOKINGS[:6] + (
            Booking('gapped_crossing', 13, 'carrier'), Booking('node_enter', 21, 'carrier'),
            Booking('node_leave', 22, 'carrier'), Booking('vacancy_probe', 23, 'minus'),
            Booking('reference_renewal', 24, 'recorded'), Booking('gapped_return', 25, 'carrier'),
        )
        idle = {6, 10, 14, 16, 18, 20, 26, 28, 30, 32, 34}
        self.assertEqual(len(idle), 11)
        self.assertTrue(all((tick + 1) % 43 not in idle for tick in idle))
        static_starts = []
        tick = 5
        for pulse in static_flip_program(True, class_restricted=True):
            static_starts.append(tick)
            tick += pulse.half_quarters // 2
        self.assertEqual(tick, 13)
        forward, back = range(13, 21, 2), range(25, 33, 2)
        launches = {booking.start for booking in bookings} | set(static_starts) | set(forward) | set(back)
        self.assertTrue(launches.isdisjoint(idle))
        assigned = {tick: Service(0, 0, 2*i) for i, tick in enumerate(forward)}
        assigned.update({tick: Service(1, 0, 7 - 2*i) for i, tick in enumerate(back)})
        remaining = iter(Service(sector, direction, carrier) for sector in range(2) for direction in range(2)
                         for carrier in range(8) if Service(sector, direction, carrier) not in assigned.values())
        table = {tick: assigned[tick] if tick in assigned else next(remaining) for tick in range(43) if tick not in idle}
        self.assertEqual(len(set(table.values())), 32)

        label = WireLabel(2, 'electron', False, 3)
        seed = {LIVE_CARRIERS[0]: 1}
        route = {tuple(x + 2 for x in carrier_frame(0, i)): tuple(x + 2 for x in carrier_frame(1, i))
                 for i in range(8)}
        channel = carrier_frame(0, 1)
        wave = {carrier_frame(0, i) + channel: amplitude for i, amplitude in enumerate((0.5, 0.5j, 0.5-0.5j))}
        trigger = OffsetTrigger(-1, (1, 1, 1), 0.25)
        for target, supplied, fires in (('electron', trigger, True), ('up', trigger, False),
                                        ('electron', None, False), ('up', None, False)):
            trace = wire_schedule(label, bookings, target=target, static_amplitudes=seed,
                                  reference_node=ReferenceNodeHandoff(seed, route),
                                  reference_renewal=ReferenceRenewal(seed, {}), crossing_state=wave,
                                  charged_current_pulse=ChargedCurrentPulse(0, 0.6j), offset_trigger=supplied,
                                  class_restricted_static=True, compact_gapped=True, serial_swap=True,
                                  **(SCHEDULE | {'other_ticks': dict.fromkeys((b.event for b in bookings), 1)}))
            by_event = {step.booking.event: step for step in trace}
            self.assertEqual(by_event['match_second'].end, by_event['offset'].booking.start)
            self.assertEqual(by_event['offset'].records.offset is not None, fires)
            self.assertEqual(by_event['gapped_crossing'].records.crossing_state,
                             {point[4:] + point[:4]: amplitude for point, amplitude in wave.items()})
            self.assertEqual(trace[-1].records.crossing_state, wave)
            self.assertEqual(trace[-1].wire, label)
            self.assertEqual(trace[-1].end, 33)

    def test_both_addresses_share_the_same_eleven_fully_quiescent_clock_slots(self) -> None:
        address_two_bookings = SHARED_NONZERO_BOOKINGS
        expected_idle = SHARED_IDLE_PHASES
        address_two_only = ADDRESS_TWO_ONLY
        seed = {LIVE_CARRIERS[0]: 1}
        trigger = OffsetTrigger(-1, (1, 1, 1), 0.25)
        cases = ((1, 'electron', trigger, False), (2, 'electron', trigger, True),
                 (2, 'up', trigger, False), (2, 'electron', None, False), (2, 'up', None, False))
        for address, target, supplied, fires in cases:
            with self.subTest(address=address, target=target, triggered=supplied is not None):
                bookings = tuple(booking for booking in address_two_bookings
                                 if address == 2 or booking.event not in address_two_only)
                label = WireLabel(address, 'electron', False, 3)
                source, destination = (2, 0) if address == 1 else (0, 1)
                route = {tuple(x + 2 for x in carrier_frame(source, i)):
                         tuple(x + 2 for x in carrier_frame(destination, i)) for i in range(8)}
                bank = {next(iter(route)): 1}
                channel = carrier_frame(source, 1)
                incoming_wire = {carrier_frame(source, i) + channel: complex(i + 1, -i) for i in range(8)}
                trace = wire_schedule(
                    label, bookings, target=target, static_amplitudes=bank, crossing_state=incoming_wire,
                    reference_node=ReferenceNodeHandoff(bank, route), reference_renewal=ReferenceRenewal(seed, {}),
                    offset_trigger=supplied, charged_current_pulse=ChargedCurrentPulse(0, 0.6j),
                    class_restricted_static=True, compact_gapped=True, serial_swap=True,
                    **(SCHEDULE | {'address': address, 'other_ticks': dict.fromkeys((b.event for b in bookings), 1)}),
                )
                occupied = [tick for step in trace for tick in range(step.booking.start, step.end)]
                self.assertEqual(len(occupied), len(set(occupied)))
                self.assertTrue(expected_idle.isdisjoint(occupied))
                self.assertTrue(all((tick + 1) % 43 not in expected_idle for tick in expected_idle))
                unused_services = set(range(43)) - expected_idle - set(occupied)
                self.assertEqual(unused_services, {4, 6, 8} if address == 1 else set())
                by_event = {step.booking.event: step for step in trace}
                if address == 2:
                    self.assertLessEqual(by_event['match_second'].end, by_event['offset'].booking.start)
                else:
                    self.assertTrue(address_two_only.isdisjoint(by_event))
                self.assertEqual(trace[-1].records.offset is not None, fires)
                self.assertEqual(by_event['gapped_crossing'].records.crossing_state,
                                 {point[4:] + point[:4]: amp for point, amp in incoming_wire.items()})
                self.assertEqual(by_event['node_leave'].records.node_bank, CarrierBank(source + 1, bank))
                self.assertEqual(trace[-1].records.crossing_state, incoming_wire)
                self.assertEqual(trace[-1].wire, label)
                self.assertEqual(trace[-1].end, 42)

    def test_two_native_cycles_on_each_reference_node_route(self) -> None:
        trigger = OffsetTrigger(-1, (1, 1, 1), 0.25, 0.6j)
        second_cycle_cases = (
            (1, 'electron', trigger, False),
            (2, 'electron', trigger, True),
            (2, 'electron', None, False),
            (2, 'down', trigger, False),
            (2, 'down', None, False),
        )
        live_plus, live_minus = LIVE_CARRIERS
        record_plus, record_minus = RECORD_CARRIERS
        seed = {live_plus: 1}
        modes = ((False, False), (True, False), (True, True))
        runs = [(compact, parallel, case, 3) for compact, parallel in modes for case in second_cycle_cases]
        # Electron label 1 and carrier 0 are antipodes.
        runs.extend((True, parallel, second_cycle_cases[0], 0) for parallel in (False, True))
        for compact, parallel, (address, target, second_trigger, second_fires), signed_axis in runs:
            with self.subTest(address=address, target=target, triggered=second_trigger is not None,
                              compact=compact, parallel=parallel, signed_axis=signed_axis):
                if address == 2:
                    bookings = BOOKINGS
                else:
                    bookings = BOOKINGS[:2] + tuple(booking._replace(start=booking.start - 3) for booking in BOOKINGS[5:])
                end_of_legs = bookings[-1].start + 1
                bookings += (Booking('vacancy_probe', end_of_legs, 'minus'),
                             Booking('reference_renewal', end_of_legs + 1, 'recorded'),
                             Booking('gapped_return', end_of_legs + 2, 'carrier'))
                finish = end_of_legs + 14
                if compact:
                    forward_start = next(booking.start for booking in bookings if booking.event == 'gapped_crossing')
                    bookings = tuple(booking._replace(start=booking.start - 8) if booking.start > forward_start
                                     else booking for booking in bookings)
                    finish -= 16
                settings = {
                    'address': address, 'horizon': 43 if compact else finish, 'quarter_ticks': 1,
                    'short_flip': True, 'charged_current': True, 'other_ticks': dict.fromkeys(
                        (booking.event for booking in bookings), 1),
                    'charged_current_pulse': ChargedCurrentPulse(0, 0.6j), 'compact_gapped': compact,
                    'parallel_swap': parallel,
                }
                source, destination = (3, 1) if address == 1 else (1, 2)
                carrier_map = {
                    tuple(x + 2 for x in carrier_frame(source - 1, i)):
                    tuple(x + 2 for x in carrier_frame(destination - 1, i)) for i in range(8)
                }
                a, b = tuple(carrier_map)[:2]
                traveling = {a: 2 + 3j, b: -4j}
                first_receiver = {live_minus: 2j, record_plus: 1 - 2j}
                label = WireLabel(address, 'electron', False, signed_axis)
                channel = carrier_frame(source - 1, 1)
                wave = {carrier_frame(source - 1, i) + channel: amplitude
                        for i, amplitude in ((0, 0.5), (1, 0.5j), (3, complex(0.5, -0.5)))}
                first = wire_schedule(
                    label, bookings, target='electron', static_amplitudes={a: 1},
                    reference_node=ReferenceNodeHandoff(traveling, carrier_map), offset_trigger=trigger,
                    crossing_state=wave if compact else None,
                    reference_renewal=ReferenceRenewal(seed, first_receiver, {live_minus: 3 + 4j}), **settings,
                )
                first_state = first[-1].records
                second = wire_schedule(
                    first[-1].wire, bookings, target=target, static_amplitudes={a: 1},
                    reference_node=ReferenceNodeHandoff(first_state.node_bank.amplitudes, carrier_map),
                    offset_trigger=second_trigger,
                    crossing_state=first_state.crossing_state,
                    reference_renewal=ReferenceRenewal(seed, first_state.renewed_reference.receiver, {live_plus: -2j}),
                    **settings,
                )

                for trace, fires in ((first, address == 2), (second, second_fires)):
                    steps = {step.booking.event: step for step in trace}
                    entered = steps['node_enter'].records.node_bank
                    left = steps['node_leave'].records.node_bank
                    self.assertEqual(entered, CarrierBank(destination, {carrier_map[a]: 2 + 3j, carrier_map[b]: -4j}))
                    self.assertEqual(left, CarrierBank(source, traveling))
                    active = gapped_crossing(label)
                    if compact:
                        active = active._replace(signed_axis=label.signed_axis)
                    self.assertEqual(steps['node_leave'].wire, active)
                    returned = steps['gapped_return']
                    self.assertLessEqual(steps['node_leave'].end, returned.booking.start)
                    self.assertEqual(returned.end - returned.booking.start, 4 if compact else 12)
                    self.assertEqual(returned.wire, label)
                    self.assertEqual(returned.records.node_bank, left)
                    self.assertEqual(trace[-1].end, finish)
                    if compact:
                        self.assertEqual(finish, 38 if address == 1 else 41)
                        expected_active = {point[4:] + point[:4]: amp for point, amp in wave.items()}
                        self.assertEqual(steps['gapped_crossing'].records.crossing_state, expected_active)
                        self.assertEqual(steps['node_leave'].records.crossing_state, expected_active)
                        self.assertEqual(returned.records.crossing_state, wave)
                    result = trace[-1].records.offset
                    if fires:
                        offset = steps['offset']
                        self.assertEqual(steps['match_second'].end, offset.booking.start)
                        self.assertTrue(offset.records.selected)
                        self.assertIsNone(steps['match_second'].records.offset)
                        self.assertAlmostEqual(result.epsilon, 0.15j)
                        self.assertAlmostEqual(det(result.wall), 0.15j)
                    else:
                        self.assertIsNone(result)
                    if address == 1:
                        self.assertNotIn('offset', steps)
                    else:
                        self.assertEqual(steps['match_second'].records.selected,
                                         trace is first or target == 'electron')

                first_renewal = first_state.renewed_reference
                self.assertEqual(first_renewal.receiver, {live_plus: 1, record_minus: 3 + 4j})
                self.assertEqual(first_renewal.outgoing.record, {record_plus: 1 - 2j})
                second_renewal = second[-1].records.renewed_reference
                self.assertEqual(second_renewal.outgoing, BoundaryStreams(seed, {record_minus: 3 + 4j}))
                self.assertEqual(second_renewal.receiver, {live_plus: 1, record_plus: -2j})
                self.assertEqual(second[0].wire, first[-1].wire)

    def test_compact_swap_budget_on_all_pairs_in_the_two_source_classes(self) -> None:
        for glue in (0, 2):
            counts = dict.fromkeys(range(3), 0)
            for i in range(8):
                for j in range(8):
                    a, b = carrier_frame(glue, i), carrier_frame(glue, j)
                    swapped, pulses = compact_swap(a, b)
                    restored, inverse_pulses = compact_swap(b, a, reverse=True)
                    self.assertEqual(swapped, b + a)
                    self.assertEqual((restored, inverse_pulses), (a + b, pulses))
                    counts[pulses] += 1
            self.assertEqual(counts, {0: 8, 1: 8, 2: 48})

    def test_coherent_compact_layers_preserve_a_superposition_of_all_64_pairs(self) -> None:
        for glue_index in (0, 2):
            wave = {carrier_frame(glue_index, a) + carrier_frame(glue_index, b): complex(a + 1, -b - 1)
                    for a in range(8) for b in range(8)}
            expected = {pair[4:] + pair[:4]: amplitude for pair, amplitude in wave.items()}
            crossed = compact_swap_state(wave, glue_index=glue_index)
            self.assertEqual(crossed, expected)
            self.assertAlmostEqual(sum(abs(value)**2 for value in crossed.values()),
                                   sum(abs(value)**2 for value in wave.values()))
            self.assertEqual(compact_swap_state(crossed, glue_index=glue_index, reverse=True), wave)

    def test_parallel_swap_matches_simultaneous_half_pulses_on_both_classes(self) -> None:
        pairs = parallel_swap_roots()
        for first, second in pairs:
            self.assertEqual(sum(a * b for a, b in zip(first, second)), 0)
        for glue_index in (0, 2):
            wave = {carrier_frame(glue_index, a) + carrier_frame(glue_index, b): complex(a + 1, -b - 1)
                    for a in range(8) for b in range(8)}
            support = set(wave)
            for root in (*pairs[0], *pairs[1]):
                support |= {reflect_pair(point, root) for point in support}
            basis = sorted(support)
            index = {point: i for i, point in enumerate(basis)}
            identity = np.eye(len(basis))
            state = np.array([wave.get(point, 0) for point in basis])
            for first, second in pairs:
                a = identity[:, [index[reflect_pair(point, first)] for point in basis]]
                b = identity[:, [index[reflect_pair(point, second)] for point in basis]]
                np.testing.assert_array_equal(a @ b, b @ a)
                # In gap units, each root generator is (I - reflection)/2.
                energies, vectors = np.linalg.eigh(identity - (a + b) / 2)
                state = vectors @ (np.exp(-1j * np.pi * energies) * (vectors.T @ state))
            crossed = parallel_swap_state(wave, glue_index=glue_index)
            self.assertEqual(crossed, {point[4:] + point[:4]: value for point, value in wave.items()})
            np.testing.assert_allclose(state, [crossed.get(point, 0) for point in basis], atol=1e-12)
            self.assertEqual(parallel_swap_state(crossed, glue_index=glue_index, reverse=True), wave)

    def test_gapped_return_requires_the_completed_node_exit(self) -> None:
        bookings = BOOKINGS + (Booking('gapped_return', 42, 'carrier'),)
        with self.assertRaisesRegex(ValueError, 'node_leave must finish before gapped_return'):
            validate_wire_schedule(bookings, **(SCHEDULE | {'horizon': 54}))

    def test_two_full_address_zero_cycles_with_only_native_actions(self) -> None:
        bookings = (
            Booking('bank_setup', 0, 'carrier'),
            Booking('position', 2, 'recorded'),
            Booking('sector', 3, 'recorded'),
            Booking('doublet', 4, 'recorded'),
            Booking('charged_current', 5, 'recorded'),
            Booking('vacancy_probe', 6, 'minus'),
            Booking('static_flip', 7, 'carrier'),
            Booking('gapped_crossing', 31, 'carrier'),
            Booking('reference_flip', 43, 'recorded'),
            Booking('glued_crossing', 67, 'recorded'),
            Booking('record_export', 79, 'recorded'),
            Booking('reference_renewal', 80, 'recorded'),
        )
        schedule = {
            'address': 0, 'horizon': 81, 'quarter_ticks': 1, 'short_flip': True, 'charged_current': True,
            'other_ticks': {booking.event: 1 for booking in bookings} | {'bank_setup': 2},
            'target': 'electron', 'fresh_record': FRESH_RECORD,
            'charged_current_pulse': ChargedCurrentPulse(0, 0.6j),
        }
        live_plus, live_minus = LIVE_CARRIERS
        record_plus, record_minus = RECORD_CARRIERS
        seed = {live_plus: 1}
        first_input = WireLabel(2, 'electron', False, 3)
        first_receiver = {live_minus: 2j, record_plus: 1 - 2j}
        first_arrival = {live_minus: 3 + 4j}
        first = wire_schedule(first_input, bookings, static_amplitudes=seed,
                              reference_renewal=ReferenceRenewal(seed, first_receiver, first_arrival), **schedule)
        first_export = first[-2].records.record_export
        first_renewal = first[-1].records.renewed_reference
        completed = Record(True, True)
        self.assertEqual(first[-2].end, 80)
        self.assertEqual(first[-3].records.heavy_record, completed)
        self.assertEqual(first_export.outgoing, completed)
        self.assertEqual(first_export.buffer, ())
        self.assertEqual(first_renewal.outgoing.record, {record_plus: 1 - 2j})
        self.assertEqual(first_renewal.receiver, {live_plus: 1, record_minus: 3 + 4j})
        self.assertEqual(first[-1].wire, WireLabel(1, 'electron', False, 7))

        second_request = ReferenceRenewal(seed, first_renewal.receiver, {live_plus: -2j})
        second = wire_schedule(first[-1].wire, bookings,
                               static_amplitudes={min(GLUE_CLASS_CARRIERS[3]): 1},
                               export_buffer=first_export.buffer, reference_renewal=second_request, **schedule)
        second_renewal = second[-1].records.renewed_reference
        self.assertEqual(second[0].wire, first[-1].wire)
        self.assertEqual(second_renewal.outgoing.live, seed)
        self.assertEqual(second_renewal.outgoing.record, {record_minus: 3 + 4j})
        self.assertEqual(second_renewal.receiver, {live_plus: 1, record_plus: -2j})
        self.assertEqual(second[-2].records.record_export.outgoing, completed)
        self.assertEqual(second[-1].wire, WireLabel(0, 'electron', True, 3))

        for trace in (first, second):
            self.assertEqual(tuple(step.booking for step in trace), bookings)
            self.assertIsNotNone(trace[0].records.record_banks)
            self.assertEqual(trace[4].records.charged_current.final_amplitude, 0.6j)
            self.assertIsNotNone(trace[5].records.vacancy_probe)
            self.assertIsNotNone(trace[6].records.static_amplitudes)
            self.assertEqual(trace[-1].end, 81)
        self.assertEqual(first[8].wire, first[7].wire)  # Generation 1 bypasses the direct flip.
        self.assertEqual(second[8].wire, second[7].wire._replace(active=False))

    def test_reference_renewal_is_ready_next_cycle_and_keeps_displaced_records(self) -> None:
        live_plus, live_minus = LIVE_CARRIERS
        record_plus, record_minus = RECORD_CARRIERS
        label = WireLabel(1, 'electron', False, 3)
        bookings = DIRECT_BOOKINGS + (Booking('reference_renewal', 63, 'recorded'),)
        schedule = DIRECT_SCHEDULE | {
            'horizon': 64, 'other_ticks': DIRECT_SCHEDULE['other_ticks'] | {'reference_renewal': 1},
        }
        seed = {live_plus: 1}
        old_live = {live_minus: 2j}
        old_record = {record_plus: 1 - 2j, record_minus: -3j}
        receiver = old_live | old_record
        for incoming_live in ({live_minus: 3 + 4j}, {live_plus: -2j}):
            with self.subTest(incoming_live=incoming_live):
                request = ReferenceRenewal(seed, receiver, incoming_live)
                trace = wire_schedule(label, bookings, fresh_record=FRESH_RECORD, reference_renewal=request, **schedule)
                self.assertIsNone(trace[-2].records.renewed_reference)
                renewed = trace[-1].records.renewed_reference
                self.assertEqual(renewed.receiver[live_plus], 1)
                self.assertNotIn(live_minus, renewed.receiver)
                self.assertEqual(renewed.outgoing, BoundaryStreams(old_live, old_record))
                self.assertEqual(trace[-1].records.heavy_record, trace[-2].records.heavy_record)
                previous, boundary = undo_open_reference_flow_tick((renewed.receiver,), renewed.outgoing,
                                                                    coupling_site=0)
                self.assertEqual(previous, (receiver,))
                self.assertEqual(boundary, BoundaryStreams(incoming_live, root_reference_preparation(seed)))
                receiver = renewed.receiver
                old_live = seed
                old_record = {record: incoming_live[live] for live, record in zip(LIVE_CARRIERS, RECORD_CARRIERS)
                              if live in incoming_live}

    def test_reference_renewal_requires_a_fresh_unit_seed(self) -> None:
        label = WireLabel(1, 'electron', False, 3)
        bookings = DIRECT_BOOKINGS + (Booking('reference_renewal', 63, 'recorded'),)
        schedule = DIRECT_SCHEDULE | {
            'horizon': 64, 'other_ticks': DIRECT_SCHEDULE['other_ticks'] | {'reference_renewal': 1},
        }
        with self.assertRaisesRegex(ValueError, 'requires a supplied seed'):
            wire_schedule(label, bookings, fresh_record=FRESH_RECORD, **schedule)
        with self.assertRaisesRegex(ValueError, 'unit positive-live seed'):
            wire_schedule(label, bookings, fresh_record=FRESH_RECORD,
                          reference_renewal=ReferenceRenewal({LIVE_CARRIERS[0]: 1j}, {}), **schedule)

    def test_glued_crossing_transports_both_carriers_and_reverses(self) -> None:
        for generation in range(3):
            source, destination = (generation + 1) % 3, (generation - 1) % 3
            for signed_axis in range(8):
                for channel_index in range(8):
                    incoming = carrier_frame(source, signed_axis) + carrier_frame(source, channel_index)
                    expected = carrier_frame(destination, channel_index) + carrier_frame(destination, signed_axis)
                    self.assertEqual(cross_glued_pair(incoming), expected)
                    self.assertEqual(cross_glued_pair(expected, reverse=True), incoming)
                for protocol in ('neutral', 'electron', 'up', 'down'):
                    label = WireLabel(generation, protocol, False, signed_axis)
                    crossed = glued_crossing(label)
                    self.assertEqual(crossed, label._replace(active=True))
                    self.assertEqual(glued_crossing(crossed), label)

    def test_record_export_shifts_the_completed_record_after_booked_crossings(self) -> None:
        label = WireLabel(1, 'electron', False, 3)
        completed = Record(True, True)
        for with_glued_crossing, buffer in ((False, ()), (True, (Record(False, False), Record(True, False)))):
            with self.subTest(with_glued_crossing=with_glued_crossing):
                bookings = DIRECT_BOOKINGS
                controls = DIRECT_SCHEDULE['controls'].copy()
                export_start = 63
                if with_glued_crossing:
                    bookings += (Booking('glued_crossing', 63, 'recorded'),)
                    export_start = 75
                bookings += (Booking('record_export', export_start, 'recorded'),)
                schedule = DIRECT_SCHEDULE | {
                    'horizon': export_start + 1, 'controls': controls,
                    'other_ticks': DIRECT_SCHEDULE['other_ticks'] | {'record_export': 1},
                }
                trace = wire_schedule(label, bookings, fresh_record=FRESH_RECORD, export_buffer=buffer, **schedule)
                reference_flip = trace[5]
                self.assertFalse(reference_flip.wire.active)
                self.assertEqual(reference_flip.records.heavy_record, completed)
                self.assertTrue(all(step.records.record_export is None for step in trace[:-1]))
                previous, exported = trace[-2:]
                self.assertEqual(previous.end, exported.booking.start)
                self.assertEqual(exported.wire, previous.wire)
                if with_glued_crossing:
                    self.assertEqual(previous.booking.event, 'glued_crossing')
                    self.assertEqual(previous.end - previous.booking.start, 12)
                    self.assertEqual(previous.wire, reference_flip.wire._replace(active=True))
                    self.assertEqual(glued_crossing(previous.wire), reference_flip.wire)
                    self.assertEqual(previous.records.heavy_record, completed)
                self.assertIsNone(exported.records.heavy_record)
                result = exported.records.record_export
                expected_outgoing, *expected_buffer = (*buffer, completed)
                self.assertEqual(result.outgoing, expected_outgoing)
                self.assertEqual(result.buffer, tuple(expected_buffer))
                self.assertEqual(undo_record_transport_tick(result.outgoing, result.buffer), (completed, buffer))

    def test_record_export_rejects_an_unfinished_reference_flip_or_glued_crossing(self) -> None:
        label = WireLabel(1, 'electron', False, 3)
        schedule = DIRECT_SCHEDULE | {
            'horizon': 76, 'other_ticks': DIRECT_SCHEDULE['other_ticks'] | {'record_export': 1},
        }
        cases = (
            (DIRECT_BOOKINGS + (Booking('record_export', 62, 'recorded'),), 'reference_flip'),
            (DIRECT_BOOKINGS + (Booking('record_export', 63, 'recorded'), Booking('glued_crossing', 64, 'recorded')),
             'glued_crossing'),
        )
        for bookings, predecessor in cases:
            with self.subTest(predecessor=predecessor):
                with self.assertRaisesRegex(ValueError, f'{predecessor} must finish before record_export'):
                    wire_schedule(label, bookings, fresh_record=FRESH_RECORD, **schedule)

    def test_record_export_requires_the_completed_writer_record(self) -> None:
        controls = DIRECT_SCHEDULE['controls'] | dict.fromkeys(
            ('position', 'sector', 'reference_flip'), lambda wire, records: wire,
        )
        schedule = DIRECT_SCHEDULE | {
            'horizon': 64, 'controls': controls, 'other_ticks': DIRECT_SCHEDULE['other_ticks'] | {'record_export': 1},
        }
        bookings = DIRECT_BOOKINGS + (Booking('record_export', 63, 'recorded'),)
        with self.assertRaisesRegex(ValueError, 'requires a completed two-bit record'):
            wire_schedule(WireLabel(1, 'electron', False, 3), bookings, **schedule)

    def test_companion_setup_prepares_both_record_banks_before_either_charge_read(self) -> None:
        bookings = (Booking('bank_setup', 0, 'carrier'),) + tuple(
            booking._replace(start=booking.start + 2) for booking in DIRECT_BOOKINGS
        )
        schedule = DIRECT_SCHEDULE | {'horizon': 65, 'other_ticks': DIRECT_SCHEDULE['other_ticks'] | {'bank_setup': 2}}
        trace = wire_schedule(WireLabel(1, 'electron', False, 3), bookings, fresh_record=FRESH_RECORD, **schedule)
        setup, position, sector = trace[:3]
        self.assertEqual(setup.end, position.booking.start)
        self.assertEqual(position.end, sector.booking.start)
        self.assertIsNone(setup.records.position_visit)
        self.assertIsNone(setup.records.sector_visit)
        banks = setup.records.record_banks
        self.assertIsNot(banks.position.active.amplitudes, banks.sector.active.amplitudes)
        self.assertIsNot(banks.position.static.amplitudes, banks.sector.static.amplitudes)
        for bank in banks:
            self.assertEqual(bank.active.visit_flags, (0, 0, 0.5, 0, 0, 0))
            self.assertEqual(bank.static.visit_flags, (0, 0.5, 0.25, 0, 0, 0))
            self.assertEqual(bank.setup_flag, 5 / 8)
            self.assertEqual((bank.active.glue_class, bank.static.glue_class), (2, 3))
            for slot in bank:
                self.assertTrue(slot.amplitudes.keys() <= GLUE_CLASS_CARRIERS[slot.glue_class])
                self.assertAlmostEqual(sum(abs(amplitude)**2 for amplitude in slot.amplitudes.values()), 1)
                # Project through the adjoint odd embedding to Lean's four-port coordinates.
                for axis in range(4):
                    coordinate = sum((carrier[axis] - 2) * amplitude / sqrt(8)
                                     for carrier, amplitude in slot.amplitudes.items())
                    self.assertAlmostEqual(coordinate, 0.5)
        self.assertEqual(position.records.record_banks, banks)
        self.assertEqual(sector.records.record_banks, banks)
        self.assertTrue(position.records.position_visit.flag)
        self.assertEqual(sector.records.heavy_record, Record(True, True))

    def test_position_cannot_start_before_bank_setup_finishes(self) -> None:
        bookings = (Booking('bank_setup', 0, 'carrier'),) + tuple(
            booking._replace(start=booking.start + 1) for booking in DIRECT_BOOKINGS
        )
        schedule = DIRECT_SCHEDULE | {'horizon': 64, 'other_ticks': DIRECT_SCHEDULE['other_ticks'] | {'bank_setup': 2}}
        with self.assertRaisesRegex(ValueError, 'bank_setup must finish before position'):
            wire_schedule(WireLabel(1, 'electron', False, 3), bookings, fresh_record=FRESH_RECORD, **schedule)

    def test_native_offset_inserts_only_the_selected_generation_two_leg(self) -> None:
        controls = dict.fromkeys(('static_flip', 'node_enter', 'node_leave'), lambda wire, records: wire)
        schedule = SCHEDULE | {'charged_current': False}
        for target in ('electron', 'up', 'down'):
            for mixing in (None, 0.6j):
                with self.subTest(target=target, mixing=mixing):
                    trigger = OffsetTrigger(-1, (2, 0.5j, -1j), 0.25, mixing)
                    trace = wire_schedule(WireLabel(2, target, False, 3), BOOKINGS[2:], target=target,
                                          controls=controls, offset_trigger=trigger, **schedule)
                    first, second, offset = trace[:3]
                    self.assertFalse(first.records.selected)
                    self.assertIsNone(first.records.offset)
                    self.assertEqual(second.end, offset.booking.start)
                    self.assertTrue(second.records.selected)
                    self.assertIsNone(second.records.offset)
                    self.assertEqual(second.records.match_first.plus, {0: 1})
                    self.assertEqual(second.records.match_second.plus, {0: 1})
                    result = offset.records.offset
                    epsilon = 0.25 if mixing is None else 0.15j
                    self.assertEqual(result.epsilon, epsilon)
                    self.assertEqual(result.wall, ((-1, 0, -1j), (2, -1, 0), (0, 0.5j, -1 + epsilon)))
                    self.assertAlmostEqual(det(result.wall), epsilon)
                    self.assertEqual(offset.wire, second.wire)

    def test_native_offset_bypasses_without_both_selection_and_trigger(self) -> None:
        controls = dict.fromkeys(('static_flip', 'node_enter', 'node_leave'), lambda wire, records: wire)
        label = WireLabel(2, 'electron', False, 3)
        # An invalid weak amplitude would raise if the trigger were evaluated.
        inactive_trigger = OffsetTrigger(-1, (1, 1, 1), 0.25, 2)
        cases = (
            (label, 'electron', None, True),
            (label, 'down', inactive_trigger, False),  # Second plus port passes by itself.
            (label, 'up', inactive_trigger, False),
            (label._replace(generation=1), 'electron', inactive_trigger, False),
            (label._replace(protocol='neutral'), 'neutral', inactive_trigger, False),
        )
        for wire, target, trigger, selected in cases:
            with self.subTest(wire=wire, target=target):
                trace = wire_schedule(wire, BOOKINGS[2:], target=target, controls=controls,
                                      offset_trigger=trigger, **(SCHEDULE | {'charged_current': False}))
                self.assertEqual(trace[1].records.selected, selected)
                self.assertIsNone(trace[2].records.offset)
                if target == 'down':
                    self.assertEqual(trace[1].records.match_second.plus, {0: 1})

    def test_native_offset_rejects_an_unfinished_second_match(self) -> None:
        schedule = SCHEDULE | {'charged_current': False, 'other_ticks': SCHEDULE['other_ticks'] | {'match_second': 2}}
        with self.assertRaisesRegex(ValueError, 'match_second must finish before offset'):
            wire_schedule(WireLabel(2, 'electron', False, 3), BOOKINGS[2:], target='electron',
                          offset_trigger=OffsetTrigger(-1, (1, 1, 1), 0.25), **schedule)

    def test_native_charged_current_uses_the_completed_sign_record(self) -> None:
        controls = dict.fromkeys(('offset', 'static_flip', 'node_enter', 'node_leave'),
                                 lambda wire, records: wire)
        # Give the full visit two ticks and book the current at its exclusive end.
        bookings = BOOKINGS[:1] + tuple(booking._replace(start=booking.start + 1) for booking in BOOKINGS[1:])
        schedule = SCHEDULE | {'horizon': 44, 'other_ticks': SCHEDULE['other_ticks'] | {'doublet': 2}}
        charges = {'neutral': 0, 'electron': -3, 'up': 2, 'down': -1}
        cases = (('neutral', 'electron', 0), ('electron', 'neutral', 1), ('up', 'down', 0), ('down', 'up', 1))
        for parent, daughter, minus in cases:
            for axis in range(4):
                with self.subTest(parent=parent, axis=axis):
                    label = WireLabel(2, parent, False, 3)
                    pulse = ChargedCurrentPulse(axis, 0.6j, parent_amplitude=1, final_amplitude=0.25j)
                    read, current, *_ = wire_schedule(
                        label, bookings, target=parent, controls=controls, charged_current_pulse=pulse, **schedule,
                    )
                    self.assertEqual(read.end, current.booking.start)
                    self.assertEqual(tuple(port.repair_probability for port in read.records.doublet), (0.5, minus))
                    self.assertIsNone(read.records.charged_current)
                    result = current.records.charged_current
                    self.assertEqual(result.daughter, label._replace(protocol=daughter))
                    self.assertEqual(result.exit_axis, axis)
                    pair = ('electron', 'neutral') if axis == 0 else ('down', 'up')
                    self.assertEqual((result.emitted, result.emitted_anti_of), pair if minus else pair[::-1])
                    self.assertEqual(charges[daughter] + charges[result.emitted] - charges[result.emitted_anti_of],
                                     charges[parent])
                    self.assertAlmostEqual(result.parent_amplitude, 0.65)
                    self.assertAlmostEqual(result.final_amplitude, 0.8j)
                    self.assertAlmostEqual(abs(result.parent_amplitude)**2 + abs(result.final_amplitude)**2, 1.0625)

    def test_native_charged_current_rejects_a_missing_or_unfinished_doublet_visit(self) -> None:
        label = WireLabel(2, 'electron', False, 3)
        pulse = ChargedCurrentPulse(0, 1)
        with self.assertRaisesRegex(ValueError, 'each required event'):
            wire_schedule(label, BOOKINGS[1:], target='electron', charged_current_pulse=pulse, **SCHEDULE)
        with self.assertRaisesRegex(ValueError, 'doublet must finish before charged_current'):
            wire_schedule(label, BOOKINGS, target='electron', charged_current_pulse=pulse,
                          **(SCHEDULE | {'other_ticks': SCHEDULE['other_ticks'] | {'doublet': 2}}))

    def test_reference_node_legs_restore_the_original_class_and_amplitudes(self) -> None:
        for address, source, destination in ((1, 3, 1), (2, 1, 2)):
            with self.subTest(address=address):
                label = WireLabel(address, 'electron', False, 3)
                source_carriers = sorted(GLUE_CLASS_CARRIERS[source])
                carrier_map = dict(zip(source_carriers, sorted(GLUE_CLASS_CARRIERS[destination]), strict=True))
                bank = {source_carriers[0]: 1 + 2j, source_carriers[5]: -3j, source_carriers[7]: 0j}
                bookings = BOOKINGS[2:] if address == 2 else BOOKINGS[5:]
                controls = {'offset': lambda wire, records: wire} if address == 2 else {}
                trace = wire_schedule(
                    label, bookings, target='electron', controls=controls, static_amplitudes=bank,
                    reference_node=ReferenceNodeHandoff(bank, carrier_map),
                    **(SCHEDULE | {'address': address, 'charged_current': False}),
                )
                crossed, entered, left = trace[-3:]
                self.assertEqual(tuple(step.end for step in (crossed, entered, left)), (41, 42, 43))
                self.assertIsNone(crossed.records.node_bank)
                self.assertEqual(entered.records.node_bank, CarrierBank(
                    destination, {carrier_map[carrier]: value for carrier, value in bank.items()},
                ))
                self.assertEqual(left.records.node_bank, CarrierBank(source, bank))
                self.assertEqual(entered.wire, crossed.wire)
                self.assertEqual(left.wire, crossed.wire)

    def test_reference_node_legs_reject_a_nonbijective_carrier_map(self) -> None:
        source = sorted(GLUE_CLASS_CARRIERS[1])
        destination = sorted(GLUE_CLASS_CARRIERS[2])
        carrier_map = dict(zip(source, destination, strict=True))
        carrier_map[source[0]] = destination[1]
        bank = {source[0]: 1}

        def pass_wire(wire, records):
            return wire

        with self.assertRaisesRegex(ValueError, 'pair the two complete classes'):
            wire_schedule(
                WireLabel(2, 'electron', False, 3), BOOKINGS, target='electron',
                controls={'charged_current': pass_wire, 'offset': pass_wire},
                static_amplitudes=bank, reference_node=ReferenceNodeHandoff(bank, carrier_map), **SCHEDULE,
            )

    def test_static_flip_pulse_words_follow_lean_matrix_order(self) -> None:
        short = (
            (1, 0, 2), (1, 2, 2), (0, 0, 6), (0, 1, 6), (0, 2, 6), (0, 3, 6),
            (1, 1, 6), (1, 3, 6), (0, 3, 2), (0, 2, 2), (0, 1, 2), (0, 0, 2),
        )
        block = ((1, 0, 1), (1, 1, 7), (1, 2, 1), (1, 3, 7))
        long = block + short[2:6] + block + short[8:12]
        self.assertEqual(static_flip_program(True), short[::-1])
        self.assertEqual(static_flip_program(False), long[::-1])

    def test_both_static_flip_words_match_lean_on_every_carrier_basis_state(self) -> None:
        def pass_wire(wire, records):
            return wire

        for short_flip, quarter_ticks, expected_ticks in ((True, 1, 24), (False, 2, 64)):
            crossing_end = expected_ticks + 12 * quarter_ticks
            bookings = (
                Booking('static_flip', 0, 'carrier'),
                Booking('gapped_crossing', expected_ticks, 'carrier'),
                Booking('node_enter', crossing_end, 'carrier'),
                Booking('node_leave', crossing_end + 1, 'carrier'),
            )
            for generation, glue_class in enumerate((2, 3, 1)):
                label = WireLabel(generation, 'electron', False, 3)
                carriers = GLUE_CLASS_CARRIERS[glue_class]
                for source in carriers:
                    with self.subTest(short_flip=short_flip, glue_class=glue_class, source=source):
                        original = {source: 1}
                        trace = wire_schedule(
                            label, bookings, address=1, horizon=crossing_end + 2, quarter_ticks=quarter_ticks,
                            short_flip=short_flip, charged_current=False, target='electron',
                            other_ticks={'node_enter': 1, 'node_leave': 1}, static_amplitudes=original,
                            controls={'node_enter': pass_wire, 'node_leave': pass_wire},
                        )
                        self.assertEqual(trace[0].end, expected_ticks)
                        self.assertEqual(trace[0].wire, label)
                        self.assertEqual(trace[1].wire, gapped_crossing(label))
                        result = trace[0].records.static_amplitudes
                        self.assertEqual(trace[-1].records.static_amplitudes, result)
                        # I - EE† + i EβE†, with E(v,i) = (v_i - 2) / sqrt(8).
                        source_vector = tuple(coordinate - 2 for coordinate in source)
                        beta_source = source_vector[2:] + source_vector[:2]
                        for dest in carriers:
                            vector = tuple(coordinate - 2 for coordinate in dest)
                            projection = sum(x * y for x, y in zip(vector, source_vector)) / 8
                            flipped = sum(x * y for x, y in zip(vector, beta_source)) / 8
                            self.assertAlmostEqual(result[dest], (dest == source) - projection + 1j * flipped)
                        self.assertAlmostEqual(sum(abs(amplitude)**2 for amplitude in result.values()), 1)
                        restored = static_flip(result, glue_class=glue_class, short_flip=short_flip, inverse=True)
                        for carrier in carriers:
                            self.assertAlmostEqual(restored[carrier], original.get(carrier, 0))

    def test_native_visits_match_the_existing_writer_for_both_reference_polarities(self) -> None:
        cases = (
            ('neutral', Record(True, False)), ('electron', Record(True, True)),
            ('up', Record(False, False)), ('down', Record(False, True)),
        )
        for colour_reference in (False, True):
            for charge_axis, (protocol, expected_record) in enumerate(cases):
                with self.subTest(protocol=protocol, colour_reference=colour_reference):
                    fresh = FRESH_RECORD._replace(colour_reference=colour_reference, selected=expected_record)
                    label = WireLabel(1, protocol, False, 3)
                    trace = wire_schedule(label, DIRECT_BOOKINGS, fresh_record=fresh, **DIRECT_SCHEDULE)
                    writer = heavy_record_writer(
                        Wire(0, False, charge_axis, 3), expected_record, position_seed=fresh.position_seed,
                        sector_seed=fresh.sector_seed, colour_reference=colour_reference,
                    )
                    self.assertEqual(trace[0].records.position_visit, writer.position_visit)
                    self.assertIsNone(trace[0].records.heavy_record)
                    self.assertEqual(trace[1].records.sector_visit, writer.sector_visit)
                    self.assertEqual(trace[1].records.heavy_record, expected_record)
                    self.assertEqual(trace[-2].wire, WireLabel(0, protocol, True, 7))
                    self.assertEqual(trace[-1].wire, WireLabel(0, protocol, False, 7))
                    self.assertEqual(trace[-1].records.heavy_record, expected_record)

    def test_reference_flip_bypasses_unmatched_records_and_nonzero_glue_addresses(self) -> None:
        for generation, selected in ((1, Record(False, True)), (0, Record(True, True))):
            with self.subTest(generation=generation, selected=selected):
                trace = wire_schedule(WireLabel(generation, 'electron', False, 3), DIRECT_BOOKINGS,
                                      fresh_record=FRESH_RECORD._replace(selected=selected), **DIRECT_SCHEDULE)
                self.assertEqual(trace[-1].wire, trace[-2].wire)
                self.assertEqual(trace[-1].records.heavy_record, Record(True, True))

    def test_native_vacancy_probe_keeps_both_outputs_and_the_wire(self) -> None:
        active_probe = DIRECT_BOOKINGS[:2] + DIRECT_BOOKINGS[3:] + (Booking('vacancy_probe', 63, 'minus'),)
        cases = (
            ('neutral', 0, (1 + 1 / sqrt(2)) / 2), ('electron', 0.5, (1 + 1 / sqrt(2)) / 2),
            ('up', 1, (1 - 1 / sqrt(2)) / 2), ('down', 0.5, (1 - 1 / sqrt(2)) / 2),
        )
        for protocol, expected, expected_active in cases:
            with self.subTest(protocol=protocol):
                label = WireLabel(1, protocol, False, 3)
                trace = wire_schedule(label, DIRECT_BOOKINGS, fresh_record=FRESH_RECORD, **DIRECT_SCHEDULE)
                probe = trace[2]
                self.assertEqual(probe.wire, label)
                self.assertEqual(probe.records.vacancy_probe.repair_probability, expected)
                self.assertAlmostEqual(probe.records.vacancy_probe.plus_probability, 1 - expected)
                self.assertFalse(probe.records.selected)
                trace = wire_schedule(label._replace(generation=0), active_probe, fresh_record=FRESH_RECORD,
                                      **(DIRECT_SCHEDULE | {'horizon': 64}))
                self.assertTrue(trace[-1].wire.active)
                self.assertEqual(trace[-1].wire, trace[-2].wire)
                self.assertAlmostEqual(trace[-1].records.vacancy_probe.repair_probability, expected_active)

    def test_gapped_crossing_reverses_all_generation_and_signed_axis_labels(self) -> None:
        for generation in range(3):
            for signed_axis in range(8):
                label = WireLabel(generation, 'electron', False, signed_axis)
                crossed = gapped_crossing(label)
                self.assertEqual(crossed.signed_axis % 2, signed_axis % 2)
                self.assertEqual(undo_gapped_crossing(crossed), label)

    def test_executes_both_wall_reads_and_matched_tests_before_crossing(self) -> None:
        label = WireLabel(2, 'electron', False, 3)
        called = []

        def charged_current(wire, records):
            self.assertEqual(tuple(read.repair_probability for read in records.doublet), (0.5, 1.0))
            called.append('charged_current')
            return wire

        def offset(wire, records):
            self.assertTrue(records.selected)
            self.assertEqual(records.match_first.plus, {0: 1})
            self.assertEqual(records.match_second.plus, {0: 1})
            called.append('offset')
            return wire

        controls = dict.fromkeys(('static_flip', 'node_enter', 'node_leave'), lambda wire, records: wire)
        controls.update(charged_current=charged_current, offset=offset)
        trace = wire_schedule(label, tuple(reversed(BOOKINGS)), target='electron', controls=controls, **SCHEDULE)
        self.assertEqual(called, ['charged_current', 'offset'])
        self.assertEqual(tuple(step.booking for step in trace), BOOKINGS)
        crossing = next(step for step in trace if step.booking.event == 'gapped_crossing')
        for name in ('doublet', 'match_first', 'match_second'):
            self.assertLessEqual(next(step.end for step in trace if step.booking.event == name), crossing.booking.start)
        self.assertEqual(crossing.end - crossing.booking.start, 12)
        self.assertEqual(crossing.wire, WireLabel(1, 'electron', True, 7))
        self.assertEqual(undo_gapped_crossing(crossing.wire), label)

    def test_unmatched_read_preserves_both_ports_and_suppresses_offset(self) -> None:
        def forbidden(wire, records):
            self.fail('The unmatched label must not trigger the offset.')

        controls = dict.fromkeys(('static_flip', 'node_enter', 'node_leave', 'charged_current'),
                                 lambda wire, records: wire)
        controls['offset'] = forbidden
        trace = wire_schedule(WireLabel(2, 'electron', False, 3), BOOKINGS, target='up',
                              controls=controls, **SCHEDULE)
        records = trace[-1].records
        self.assertFalse(records.selected)
        self.assertEqual(records.match_first.repair_probability, 0.5)
        self.assertEqual(records.match_second.plus_probability, 0)
        self.assertEqual(records.match_second.repair_probability, 1)

    def test_rejects_missing_reordered_or_overlapping_visits(self) -> None:
        with self.assertRaisesRegex(ValueError, 'each required event'):
            validate_wire_schedule(BOOKINGS[:3] + BOOKINGS[4:], **SCHEDULE)
        reordered = list(BOOKINGS)
        reordered[2] = reordered[2]._replace(start=3)
        reordered[3] = reordered[3]._replace(start=2)
        with self.assertRaisesRegex(ValueError, 'match_first must finish before match_second'):
            validate_wire_schedule(reordered, **SCHEDULE)
        wrong_branch = BOOKINGS[:2] + (BOOKINGS[2]._replace(branch='minus'),) + BOOKINGS[3:]
        with self.assertRaisesRegex(ValueError, 'match_first has the wrong live branch'):
            validate_wire_schedule(wrong_branch, **SCHEDULE)
        with self.assertRaisesRegex(ValueError, 'cannot overlap'):
            validate_wire_schedule(BOOKINGS, **(SCHEDULE | {
                'other_ticks': SCHEDULE['other_ticks'] | {'offset': 2},
            }))

    def test_pre_crossing_reads_are_the_extra_constraint(self) -> None:
        early_crossing = tuple(booking._replace(start=start) for booking, start in
                               zip(BOOKINGS, (36, 37, 38, 39, 40, 0, 24, 41, 42), strict=True))
        with self.assertRaisesRegex(ValueError, 'doublet must finish before gapped_crossing'):
            validate_wire_schedule(early_crossing, **SCHEDULE)
        blocks = validate_wire_schedule(early_crossing, **SCHEDULE, reads_before_crossing=False)
        self.assertEqual(blocks[1], (Booking('gapped_crossing', 24, 'carrier'), 36))
