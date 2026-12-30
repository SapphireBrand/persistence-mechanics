"""Send two reference words around a square on the booked port ticks.

Both routes carry the same initial reference. One relay can inject a
phase offset into its outgoing word. Timestamped phase words allow the
comparison to account for the different times spent waiting for a link.
"""

from __future__ import annotations

import argparse
from typing import NamedTuple

from pmk_duplex_schedule import (
    DIRECTIONS, PERIOD, REFERENCE_PHASE, Direction, neighbor, refresh_port_pair, transfer,
)
from pmk_link_schedule import opposite


ORIGIN = (0, 2, 0)
SIDE = 4
R, S = DIRECTIONS[:2]
ROUTES = {'A': (R, S), 'B': (S, R)}
MEETING_SITE = neighbor(neighbor(ORIGIN, R, SIDE), S, SIDE)
ADJACENT_ROUTES = {'A': (opposite(R), S), 'B': (S, opposite(R))}
RELAYS = {
    'A': neighbor(ORIGIN, R, SIDE),
    'B': neighbor(ORIGIN, S, SIDE),
    'C': neighbor(MEETING_SITE, S, SIDE),
}


class PhaseWord(NamedTuple):
    tick: int
    phase: int

    def at(self, tick: int) -> int:
        """Express this stamped reference phase relative to a later tick."""
        return (self.phase + tick - self.tick) % PERIOD


class Packet(NamedTuple):
    site: Direction
    completed_hops: int
    word: PhaseWord


class Handoff(NamedTuple):
    tick: int
    route: str
    sender: Direction
    receiver: Direction
    reference_phase: int


class Comparison(NamedTuple):
    tick: int
    phase_a: int
    phase_b: int

    @property
    def difference(self) -> int:
        """Signed B-minus-A phase difference in clock ticks."""
        half = PERIOD // 2
        return (self.phase_b - self.phase_a + half) % PERIOD - half


class Repair(NamedTuple):
    sent_tick: int
    applied_tick: int
    sender: Direction
    relay: Direction
    adjustment: int
    offset_after: int


class RepairTrial(NamedTuple):
    initial: Comparison
    repair: Repair
    checks: tuple[Comparison, Comparison]


class Diagnosis(NamedTuple):
    relay: str | None
    offset: int | None


class DiagnosisTrial(NamedTuple):
    left: Comparison
    right: Comparison
    report_ticks: tuple[int, int]
    diagnosed_tick: int
    result: Diagnosis


class DiagnosedRepairTrial(NamedTuple):
    diagnosis: DiagnosisTrial
    repair: Repair | None
    checks: tuple[tuple[Comparison, Comparison], ...]


def simulate(
    relay_offset: int = 0, *, start_tick: int = 0
) -> tuple[list[Handoff], list[int], Comparison]:
    return trace_plaquette(ORIGIN, ROUTES, {RELAYS['B']: relay_offset}, start_tick=start_tick)


def trace_plaquette(
    origin: Direction, routes: dict[str, tuple[Direction, Direction]],
    relay_offsets: dict[Direction, int], *, start_tick: int = 0, side: int | None = SIDE,
) -> tuple[list[Handoff], list[int], Comparison]:
    """Run until both reference words are available at a comparison slot."""
    if start_tick < 0 or start_tick % PERIOD:
        raise ValueError('start the reference trial at a refresh boundary')
    packets = dict.fromkeys(routes, Packet(origin, 0, PhaseWord(start_tick, 0)))
    handoffs: list[Handoff] = []
    waiting: list[int] = []
    # The later-first route must wait for the next refresh. Its arrival
    # can miss that refresh's comparison slot.
    for tick in range(start_tick, start_tick + 3 * PERIOD):
        if tick % PERIOD == REFERENCE_PHASE:
            a, b = packets['A'], packets['B']
            if a.completed_hops == b.completed_hops == 2:
                if a.site != b.site:
                    raise ValueError('the two routes ended at different sites')
                return handoffs, waiting, Comparison(tick, a.word.at(tick), b.word.at(tick))
            waiting.append(tick)

        pair = refresh_port_pair(tick)
        if pair is None:
            continue
        published: dict[Direction, tuple[str, PhaseWord]] = {}
        for name, packet in packets.items():
            route = routes[name]
            hop = packet.completed_hops
            if hop < len(route) and route[hop] == pair.write_to:
                offset = relay_offsets.get(packet.site, 0) if hop == 1 else 0
                word = PhaseWord(tick, (packet.word.at(tick) + offset) % PERIOD)
                if packet.site in published:
                    raise ValueError('two packets requested the same write')
                published[packet.site] = name, word

        for receiver, (name, word) in transfer(published, tick, side, continuous=False).items():
            sender, hops, _ = packets[name]
            packets[name] = Packet(receiver, hops + 1, word)
            handoffs.append(Handoff(tick, name, sender, receiver, word.phase))
    raise ValueError('the scheduled routes did not reach a comparison slot')


def next_refresh(tick: int) -> int:
    return PERIOD * (tick // PERIOD + 1)


def send_value(
    source: Direction, direction: Direction, value: int, earliest_tick: int,
    *, side: int | None = SIDE, booked_writes: set[tuple[int, Direction]] | None = None,
) -> tuple[int, Direction, int]:
    """Send one word on the next booked tick for the link."""
    for tick in range(earliest_tick, earliest_tick + PERIOD):
        pair = refresh_port_pair(tick)
        if pair is not None and pair.write_to == direction:
            if booked_writes is not None:
                while (tick, source) in booked_writes:
                    tick += PERIOD
                booked_writes.add((tick, source))
            (receiver, received), = transfer({source: value}, tick, side, continuous=False).items()
            return tick, receiver, received
    raise ValueError('the link has no booked write')


def send_correction(
    source: Direction, relay: Direction, adjustment: int, after_tick: int, relay_offset: int,
    *, side: int | None = SIDE,
) -> Repair:
    """Apply a correction at the addressed relay after its scheduled arrival."""
    direction = next(direction for direction in DIRECTIONS if neighbor(source, direction, side) == relay)
    sent, receiver, received = send_value(source, direction, adjustment, after_tick + 1, side=side)
    if receiver != relay:
        raise ValueError('the correction did not reach its relay')
    applied = next(tick for tick in range(sent + 1, sent + 1 + PERIOD)
                   if refresh_port_pair(tick) is None)
    return Repair(sent, applied, source, relay, adjustment, (relay_offset + received) % PERIOD)


def simulate_repair(relay_offset: int = 1) -> RepairTrial:
    """Send a correction to the designated B relay and check two later probes."""
    _, _, initial = simulate(relay_offset)
    repair = send_correction(MEETING_SITE, RELAYS['B'], -initial.difference, initial.tick, relay_offset)

    _, _, first = simulate(repair.offset_after, start_tick=next_refresh(repair.applied_tick))
    _, _, second = simulate(repair.offset_after, start_tick=next_refresh(first.tick))
    return RepairTrial(initial, repair, (first, second))


def identify_relay(left: int, right: int) -> Diagnosis:
    """Infer a single relay error from B-A and C-B."""
    if left == right == 0:
        return Diagnosis(None, 0)
    if right == 0:
        return Diagnosis('A', -left)
    if left == 0:
        return Diagnosis('C', right)
    if (left + right) % PERIOD == 0:
        return Diagnosis('B', left)
    return Diagnosis(None, None)


def paired_comparisons(
    relay_offsets: dict[Direction, int], *, start_tick: int = 0,
) -> tuple[Comparison, Comparison, Direction]:
    """Run both squares on the same clock and check their port bookings."""
    left_hops, _, left = trace_plaquette(ORIGIN, ROUTES, relay_offsets, start_tick=start_tick)
    right_hops, _, right = trace_plaquette(MEETING_SITE, ADJACENT_ROUTES, relay_offsets,
                                          start_tick=start_tick)
    hops = left_hops + right_hops
    if len({(h.tick, h.sender) for h in hops}) != len(hops):
        raise ValueError('the probes compete for a write')
    if len({(h.tick, h.receiver) for h in hops}) != len(hops):
        raise ValueError('the probes compete for a read')
    return left, right, right_hops[-1].receiver


def diagnose(relay_offsets: dict[Direction, int]) -> DiagnosisTrial:
    """Compare the two edge-sharing squares and deliver the second result."""
    left, right, report_from = paired_comparisons(relay_offsets)

    # The report returns through C to the meeting site of the first square.
    first_tick, relay, word = send_value(report_from, R, right.difference, right.tick + 1)
    second_tick, receiver, word = send_value(relay, opposite(S), word, first_tick + 1)
    if receiver != MEETING_SITE:
        raise ValueError('the comparison report missed its destination')
    diagnosed = next(tick for tick in range(second_tick + 1, second_tick + 1 + PERIOD)
                     if refresh_port_pair(tick) is None)
    return DiagnosisTrial(left, right, (first_tick, second_tick), diagnosed,
                          identify_relay(left.difference, word))


def simulate_diagnosed_repair(relay_offsets: dict[Direction, int]) -> DiagnosedRepairTrial:
    """Correct the relay identified by both reports and rerun the two squares."""
    trial = diagnose(relay_offsets)
    result = trial.result
    if result.offset is None:
        raise ValueError('the two reports do not identify a single relay to correct')

    offsets = relay_offsets.copy()
    repair = None
    ready_tick = trial.diagnosed_tick
    if result.relay is not None:
        relay = RELAYS[result.relay]
        repair = send_correction(MEETING_SITE, relay, -result.offset, ready_tick, offsets.get(relay, 0))
        offsets[relay] = repair.offset_after
        ready_tick = repair.applied_tick

    checks = []
    for _ in range(2):
        left, right, _ = paired_comparisons(offsets, start_tick=next_refresh(ready_tick))
        checks.append((left, right))
        ready_tick = max(left.tick, right.tick)
    return DiagnosedRepairTrial(trial, repair, tuple(checks))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offset', type=int, default=1, help='injected relay phase offset')
    parser.add_argument('--relay', choices=RELAYS, help='limit the diagnosis demo to this relay')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--repair', action='store_true', help='send a correction and run two further probes')
    mode.add_argument('--diagnose', action='store_true', help='identify a single offset from two squares')
    mode.add_argument('--diagnose-repair', action='store_true',
                      help='identify and correct the offset, then rerun both squares twice')
    args = parser.parse_args()
    if args.diagnose_repair:
        for relay in (args.relay,) if args.relay else RELAYS:
            trial = simulate_diagnosed_repair({RELAYS[relay]: args.offset})
            result = trial.diagnosis.result
            print(f'Injected {args.offset:+d} at {relay} {RELAYS[relay]}')
            if trial.repair is not None:
                repair = trial.repair
                print(f'  Inferred {result.relay} at {result.offset:+d} on tick {trial.diagnosis.diagnosed_tick}')
                print(f'  Sent {repair.adjustment:+d} on tick {repair.sent_tick}, '
                      f'applied on tick {repair.applied_tick}')
            for left, right in trial.checks:
                print(f'  Checks at ticks {left.tick} and {right.tick}, '
                      f'B-A={left.difference:+d}, C-B={right.difference:+d}')
        return
    if args.diagnose:
        for relay in (args.relay,) if args.relay else RELAYS:
            trial = diagnose({RELAYS[relay]: args.offset})
            result = trial.result
            print(f'Injected {args.offset:+d} at {relay} {RELAYS[relay]}')
            print(f'  Compared B-A={trial.left.difference:+d}, C-B={trial.right.difference:+d}')
            print(f'  Report transferred on ticks {trial.report_ticks[0]} and {trial.report_ticks[1]}')
            if result.relay is not None:
                print(f'  Tick {trial.diagnosed_tick}, inferred {result.relay} '
                      f'{RELAYS[result.relay]} at {result.offset:+d}')
            else:
                status = 'no relative offset' if result.offset == 0 else 'inconclusive'
                print(f'  Tick {trial.diagnosed_tick}, {status}')
        return
    if args.repair:
        trial = simulate_repair(args.offset)
        repair = trial.repair
        print(f'Tick {trial.initial.tick:3d}, measured difference {trial.initial.difference:+d}')
        print(f'Tick {repair.sent_tick:3d}, {repair.sender} sent {repair.adjustment:+d} to {repair.relay}')
        print(f'Tick {repair.applied_tick:3d}, relay applied correction, offset {repair.offset_after}')
        for check in trial.checks:
            print(f'Tick {check.tick:3d}, compared A={check.phase_a}, B={check.phase_b}, '
                  f'difference {check.difference:+d}')
        return
    for offset in (0, args.offset):
        handoffs, waiting, result = simulate(offset)
        print(f'Relay offset {offset:+d}')
        events = [(tick, 'waiting for both references') for tick in waiting]
        for handoff in handoffs:
            events.append((handoff.tick, f'route {handoff.route} '
                           f'{handoff.sender} -> {handoff.receiver}, phase {handoff.reference_phase}'))
        for tick, event in sorted(events):
            print(f'  Tick {tick:2d}, {event}')
        print(f'  Tick {result.tick:2d}, compared A={result.phase_a}, B={result.phase_b}. '
              f'Difference {result.difference:+d} ticks.')


if __name__ == '__main__':
    main()
