from dataclasses import replace
from math import exp, expm1, fsum, isclose
from collections import Counter
from random import Random
from unittest import TestCase

from pmk_backpressure import Carrier
from pmk_decay_traffic import CarrierOffer, run_decay_traffic_refresh
from pmk_decay_trigger import (
    ELECTRON, EntropicDrag, LocalDecayLedger, assess_decay, ledger_triggered_decay, sample_ledger_triggered_decay,
)
from pmk_packet_admission import OccupancyKey, TaggedPacket
from pmk_packet_integrity import Packet
from pmk_muon_decay import (
    MUON,
    MuonDaughterStarts,
    muon_decay,
    undo_muon_decay,
    undo_muon_decay_event,
)
from pmk_muon_decay_timing import (
    MUON_DECAY_RATE_PER_SECOND,
    sample_muon_decay_refresh,
    sample_timed_muon_decay_event,
    sample_timed_positive_muon_decay_event,
)


class MuonDecayTests(TestCase):
    def test_live_carrier_spike_hands_off_only_the_muon(self) -> None:
        site = (0, 0, 0)
        center = tuple(Carrier(site, mode) for mode in range(16))
        traffic_sites = ((1, 1, 0), (1, 0, 1), (0, 1, 1))
        extra = Carrier((1, -1, 0), 0)
        sinks = ((-1, -1, 0), (-1, 0, -1))
        focal = Packet('focal', b'particle', (site,))
        registers = dict.fromkeys(center)
        registers[center[15]] = TaggedPacket(focal, OccupancyKey(15, 0))
        for donor, count in zip(traffic_sites, (2, 16, 16), strict=True):
            for mode in range(count):
                packet = Packet(f'{donor}/{mode}', bytes([mode]), (donor, site))
                registers[Carrier(donor, mode)] = TaggedPacket(packet, OccupancyKey(mode, 0))
        registers[extra] = TaggedPacket(Packet('spike', b'extra', (extra.site, site)), OccupancyKey(0, 0))
        for sink, count in zip(sinks, (2, 15), strict=True):
            registers.update(dict.fromkeys(Carrier(sink, mode) for mode in range(count)))
        before = Counter(packet for packet in registers.values() if packet is not None)
        ledgers = []
        attempts = []
        blocked = []
        landings = []
        for i, count in enumerate((2, 16, 16)):
            drain = [] if i == 0 else [
                CarrierOffer(center[mode], Carrier(sinks[i - 1], mode))
                for mode in range(2 if i == 1 else 15)
            ]
            traffic = [CarrierOffer(Carrier(traffic_sites[i], mode), center[mode]) for mode in range(count)]
            if i == 2:
                traffic.append(CarrierOffer(extra, center[0]))
            result = run_decay_traffic_refresh(
                registers, drain + traffic, site=site, focal_packet=focal,
            )
            ledgers.append(result.ledger)
            attempts.append((result.focal_attempts, result.background_attempts))
            blocked_offers = {offer for offer, status in result.admissions if status == 'key occupied'}
            expected_blocked = set(traffic[15:]) if i else set()
            self.assertEqual(blocked_offers, expected_blocked)
            self.assertTrue(all(registers[offer.source] is not None for offer in blocked_offers))
            self.assertEqual(result.registered_transfers, set(drain + traffic) - expected_blocked)
            blocked.append(len(blocked_offers))
            landings.append((
                sum(offer.destination.site == site for offer in result.registered_transfers),
                sum(offer.source.site == site for offer in result.registered_transfers),
            ))

        self.assertEqual([ledger.background_writes for ledger in ledgers], [2, 16, 17])
        self.assertEqual(attempts, [(0, 2), (0, 18), (0, 32)])
        decisions = [assess_decay(MUON, ledger) for ledger in ledgers]
        self.assertEqual([decision.crisis for decision in decisions], [False, False, True])
        self.assertTrue(all(decision.drag is None and decision.drag_over_budget is None for decision in decisions))
        self.assertEqual(blocked, [0, 1, 2])
        self.assertEqual(landings, [(2, 0), (15, 2), (15, 15)])
        self.assertEqual(registers[center[15]].packet, focal)
        self.assertEqual(registers[extra].packet.name, 'spike')
        self.assertEqual(Counter(packet for packet in registers.values() if packet is not None), before)

        inputs = ((1, 1j), -23, (91, -8))
        muon = ledger_triggered_decay(MUON, ledgers, *inputs, scale=7)
        self.assertIsNotNone(muon)
        self.assertEqual(muon.trigger_refresh, 3)
        self.assertEqual(muon.decay_refresh, 3)
        self.assertTrue(muon.decision.writes_over_capacity)
        self.assertIsNone(muon.decision.drag_over_budget)
        self.assertEqual(undo_muon_decay(muon.event.decay, scale=7), inputs)
        self.assertTrue(assess_decay(ELECTRON, ledgers[-1]).crisis)
        self.assertIsNone(ledger_triggered_decay(ELECTRON, ledgers, *inputs, scale=7))

        # Supply an independent cost fixture at refresh 2, when writes equal capacity.
        priced = replace(ledgers[1], entropic_drag=EntropicDrag(2, 3, 1, 8, background_drag=3))
        priced_trace = (ledgers[0], priced, ledgers[2])
        muon = ledger_triggered_decay(MUON, priced_trace, *inputs, scale=7)
        self.assertIsNotNone(muon)
        self.assertEqual(muon.decay_refresh, 2)
        self.assertEqual(muon.decision.drag, 9)
        self.assertTrue(muon.decision.drag_over_budget)
        self.assertFalse(muon.decision.writes_over_capacity)
        self.assertIsNone(ledger_triggered_decay(ELECTRON, priced_trace, *inputs, scale=7))

    def test_live_ledger_counts_only_occupied_local_offers(self) -> None:
        source, relay, destination = (Carrier(site, 0) for site in ((1, 1, 0), (0, 0, 0), (-1, -1, 0)))
        remote_source, remote_destination = (Carrier(site, 0) for site in ((2, 2, 0), (3, 3, 0)))
        focal = Packet('focal', b'payload', (source.site, relay.site, destination.site))
        tagged = TaggedPacket(focal, OccupancyKey(0, 0))
        remote = TaggedPacket(Packet('remote', b'other', (remote_source.site, remote_destination.site)),
                              OccupancyKey(0, 0))
        registers = {source: tagged, relay: None, destination: None, remote_source: remote,
                     remote_destination: None}
        drag = EntropicDrag(complexity=2, transitions=2, toll_per_transition=5, budget=9)
        result = run_decay_traffic_refresh(
            registers, (CarrierOffer(source, relay), CarrierOffer(relay, destination),
                        CarrierOffer(remote_source, remote_destination)),
            site=relay.site, focal_packet=focal, entropic_drag=drag,
        )
        self.assertEqual(result.ledger, LocalDecayLedger(1, entropic_drag=drag))
        self.assertEqual((result.focal_attempts, result.background_attempts), (1, 0))
        decision = assess_decay(MUON, result.ledger)
        self.assertEqual(decision.drag, 20)
        self.assertTrue(decision.drag_over_budget)
        self.assertEqual([status for _, status in result.admissions], ['admitted', 'source empty', 'admitted'])
        self.assertEqual(result.registered_transfers, {CarrierOffer(source, relay)})
        self.assertEqual(registers[relay], tagged)
        self.assertIsNone(registers[destination])

    def test_occupied_destination_blocks_without_registering_a_landing(self) -> None:
        source = Carrier((1, 1, 0), 0)
        destination = Carrier((0, 0, 0), 0)
        focal = Packet('focal', b'payload', (source.site, destination.site))
        incoming = TaggedPacket(focal, OccupancyKey(0, 0))
        resident = TaggedPacket(Packet('resident', b'other', (destination.site,)), OccupancyKey(1, 0))
        registers = {source: incoming, destination: resident}
        offer = CarrierOffer(source, destination)
        result = run_decay_traffic_refresh(registers, [offer], site=destination.site, focal_packet=focal)
        self.assertEqual(result.ledger.requested_writes, 1)
        self.assertEqual(result.admissions, ((offer, 'destination occupied'),))
        self.assertEqual(result.registered_transfers, frozenset())
        self.assertEqual(registers, {source: incoming, destination: resident})

    def test_ledger_crisis_requires_overflow_and_preserves_electron_lock(self) -> None:
        # The foreground costs six units of drag and requests twelve writes.
        drag = EntropicDrag(2, 3, 1, 8, background_drag=2)
        at_capacity = LocalDecayLedger(12, background_writes=4, entropic_drag=drag)
        cases = (
            (at_capacity, False, False),
            (replace(at_capacity, entropic_drag=replace(drag, background_drag=3)), True, False),
            (replace(at_capacity, background_writes=5), False, True),
            (replace(at_capacity, entropic_drag=None), None, False),
            (replace(at_capacity, background_writes=5, entropic_drag=None), None, True),
        )
        for ledger, drag_over_budget, writes_over_capacity in cases:
            with self.subTest(ledger=ledger):
                muon = assess_decay(MUON, ledger)
                electron = assess_decay(ELECTRON, ledger)
                self.assertEqual(muon[:4], electron[:4])
                self.assertEqual(muon.drag_over_budget, drag_over_budget)
                self.assertEqual(muon.writes_over_capacity, writes_over_capacity)
                self.assertEqual(muon.successor, ELECTRON)
                self.assertEqual(muon.eligible, writes_over_capacity or drag_over_budget is True)
                self.assertTrue(electron.locked)
                self.assertFalse(electron.eligible)

    def test_ledger_spike_hands_off_in_same_refresh_and_crossing_reverses(self) -> None:
        quiet = LocalDecayLedger(12)
        full = replace(quiet, background_writes=4)
        spike = replace(full, background_writes=5)
        inputs = ((1, 1j), -23, (91, -8))
        for particle, trace in ((MUON, [quiet, full] * 10), (ELECTRON, [spike] * 10)):
            self.assertIsNone(ledger_triggered_decay(particle, trace, *inputs, scale=7))

        def history():
            yield from (quiet, full, spike)
            self.fail('The handoff read past the first eligible crisis.')

        result = ledger_triggered_decay(MUON, history(), *inputs, scale=7)
        self.assertIsNotNone(result)
        self.assertEqual(result.trigger_refresh, 3)
        self.assertEqual(result.decay_refresh, 3)
        self.assertEqual(undo_muon_decay_event(result.event, scale=7), (*inputs, None))

    def test_simulated_traffic_draws_only_the_crisis_arrival(self) -> None:
        quiet = LocalDecayLedger(1, 2)
        spike = LocalDecayLedger(1, 16)
        inputs = ((1, 1j), -23, (91, -8))
        refresh_seconds = 1e-7
        waits = set()
        for seed in (1, 17, 42):
            with self.subTest(seed=seed):
                rng, expected_rng = Random(seed), Random(seed)
                expected_refresh = sample_muon_decay_refresh(expected_rng, refresh_seconds=refresh_seconds)
                sampled = sample_ledger_triggered_decay(
                    MUON, spike, *inputs, rng=rng, scale=7, refresh_seconds=refresh_seconds,
                )
                observed = ledger_triggered_decay(MUON, [quiet] * (expected_refresh - 1) + [spike], *inputs, scale=7)
                self.assertIsNotNone(sampled)
                self.assertEqual(sampled, observed)
                self.assertEqual(sampled.decay_refresh, expected_refresh)
                self.assertEqual(undo_muon_decay(sampled.event.decay, scale=7), inputs)
                self.assertEqual(rng.getstate(), expected_rng.getstate())
                waits.add(sampled.trigger_refresh)
        self.assertEqual(len(waits), 3)

        rng = Random(42)
        for particle, ledger in ((MUON, quiet), (ELECTRON, spike)):
            self.assertIsNone(sample_ledger_triggered_decay(
                particle, ledger, *inputs, rng=rng, scale=7, refresh_seconds=refresh_seconds,
            ))
        self.assertEqual(rng.getstate(), Random(42).getstate())

    def test_muon_clock_uses_paper_rate(self) -> None:
        self.assertAlmostEqual(1e6 / MUON_DECAY_RATE_PER_SECOND, 2.20, places=10)

    def test_decay_clock_mean_and_survival(self) -> None:
        rng = Random(43)
        refresh_seconds = 2e-8
        samples = [sample_muon_decay_refresh(rng, refresh_seconds=refresh_seconds) for _ in range(20000)]
        self.assertGreaterEqual(min(samples), 1)
        hazard = MUON_DECAY_RATE_PER_SECOND * refresh_seconds
        expected_mean_seconds = refresh_seconds / -expm1(-hazard)
        observed_mean_seconds = refresh_seconds * fsum(samples) / len(samples)
        self.assertAlmostEqual(observed_mean_seconds, expected_mean_seconds, delta=6e-8)
        survived = sum(refresh > 100 for refresh in samples) / len(samples)
        self.assertAlmostEqual(survived, exp(-100 * hazard), delta=0.018)

    def test_both_timed_handoffs_keep_supplied_starts_and_reverse(self) -> None:
        spinor, word = (1, 1j), -23
        duration = 1e-24
        reference_rng = Random(13)
        expected_refresh = sample_muon_decay_refresh(reference_rng, refresh_seconds=duration)
        channels = (
            (sample_timed_muon_decay_event, ('electron', 'muon neutrino', 'electron antineutrino'), -1),
            (sample_timed_positive_muon_decay_event, ('positron', 'muon antineutrino', 'electron neutrino'), 1),
        )
        for sample, names, charge in channels:
            for records in ((), (91, -8)):
                with self.subTest(charge=charge, records=records):
                    starts = MuonDaughterStarts(*(object() for _ in names))
                    inputs = spinor, word, records
                    rng = Random(13)
                    result = sample(*inputs, rng=rng, scale=7, refresh_seconds=duration, daughter_starts=starts)
                    self.assertGreater(result.refresh, 2**53)
                    self.assertEqual(result.refresh, expected_refresh)
                    self.assertEqual(rng.getstate(), reference_rng.getstate())
                    self.assertEqual(tuple(product.name for product in result.event.decay.products), names)
                    self.assertEqual(sum(product.charge for product in result.event.decay.products), charge)
                    self.assertIs(result.event.daughter_starts, starts)
                    self.assertEqual(undo_muon_decay_event(result.event, scale=7), (*inputs, starts))
        for invalid in (0, -1, float('inf'), float('nan')):
            with self.assertRaisesRegex(ValueError, 'finite and positive'):
                sample_muon_decay_refresh(Random(13), refresh_seconds=invalid)

    def test_charge_and_color(self) -> None:
        result = muon_decay((1, 0), 0, (), scale=1)
        self.assertEqual(tuple(p.name for p in result.products),
                         ('electron', 'muon neutrino', 'electron antineutrino'))
        self.assertEqual(sum(p.charge for p in result.products), MUON.charge)
        self.assertEqual({p.color for p in result.products}, {MUON.color})

    def test_spin_generators_match_parent_doublet(self) -> None:
        up = muon_decay((1, 0), 0, (), scale=1).spin_amplitudes()
        down = muon_decay((0, 1), 0, (), scale=1).spin_amplitudes()

        # Sum the one-particle angular momentum generators (hbar = 1).
        for state, twice_m in ((up, 1), (down, -1)):
            self.assertEqual({key: sum(key) * value for key, value in state.items()},
                             {key: twice_m * value for key, value in state.items()})

        for direction, source, target in ((1, down, up), (-1, up, down),
                                           (1, up, {}), (-1, down, {})):
            shifted = {}
            for spins, amplitude in source.items():
                for axis, spin in enumerate(spins):
                    if spin == -direction:
                        dest = spins[:axis] + (direction,) + spins[axis + 1:]
                        shifted[dest] = shifted.get(dest, 0) + amplitude
            self.assertEqual({s: a for s, a in shifted.items() if a},
                             {s: a for s, a in target.items() if a})

    def test_norm_and_exact_crossing_inverse(self) -> None:
        spinor = (3 + 4j, 2 - 7j)
        for records in ((), (91, -8)):
            for word in (-23, 0, 23):
                with self.subTest(records=records, word=word):
                    result = muon_decay(spinor, word, records, scale=7)
                    quotient, remainder = divmod(word, 7)
                    self.assertEqual(result.coarse_word, quotient)
                    self.assertEqual((result.outgoing_record, *result.records), (*records, remainder))
                    self.assertEqual(undo_muon_decay(result, scale=7), (spinor, word, records))
                    self.assertTrue(isclose(sum(abs(a)**2 for a in result.spin_amplitudes().values()),
                                            sum(abs(a)**2 for a in spinor)))
