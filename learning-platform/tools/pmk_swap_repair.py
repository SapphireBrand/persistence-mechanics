"""Run phase repair and reference-paced data on the six-axis swap schedule."""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from typing import NamedTuple, TypeVar

from pmk_backpressure import PORT_PHASE as DATA_PORT_PHASE, simulate_reference
from pmk_cycle import PERIOD
from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import PORTS, opposite
from pmk_plaquette import (
    ADJACENT_ROUTES, MEETING_SITE, ORIGIN, R, RELAYS, ROUTES, S, Comparison,
    PhaseWord, Repair, identify_relay, next_refresh,
)
from pmk_swap_schedule import COMMIT_PHASE, service_slots, swap_axis


SLOTS = service_slots(1)
PORT_PHASES = {direction: phase for phase, axis in SLOTS.items()
               for direction in (axis, opposite(axis))}
COMPARE_PHASE = COMMIT_PHASE
BLOCK_TICKS = COMMIT_PHASE // 3
Word = TypeVar('Word')


class ControlLink(NamedTuple):
    tick: int
    source: Direction
    direction: Direction


class Trial(NamedTuple):
    comparisons: tuple[int, int]
    diagnosed_relay: str | None
    repair: Repair | None
    followups: tuple[tuple[int, int], ...]
    control_links: tuple[ControlLink, ...]


def phase_corrections(
    samples: dict[Direction, list[PhaseWord]], offsets: dict[Direction, int], tick: int,
) -> tuple[Repair, ...]:
    """Compare four adjacent timestamps and apply no changes until all votes are read."""
    repairs = []
    for site, stamps in samples.items():
        phases = Counter(stamp.at(tick) for stamp in stamps)
        for phase, count in phases.items():
            if count < 3:
                continue
            own = (tick + offsets[site]) % PERIOD
            adjustment = Comparison(tick, own, phase).difference
            if adjustment:
                repairs.append(Repair(max(stamp.tick for stamp in stamps), tick, site, site,
                                      adjustment, (offsets[site] + adjustment) % PERIOD))
    return tuple(repairs)


def repair_blocks(
    offsets: dict[Direction, int], side: int, *, inject_at: int = 0,
) -> tuple[tuple[tuple[Repair, ...], ...], dict[Direction, int]]:
    """Run the same two-swap phase check in each of the three blocks.

    The two axes give every node four adjacent plaquettes. Require three
    agreeing neighbors before using their phase, so one faulty neighbor
    cannot cause a healthy node to change. Apply all corrections together.
    """
    starts = range(0, COMMIT_PHASE, BLOCK_TICKS)
    if side < 4 or side % 2 or inject_at not in starts:
        raise ValueError('Use an even side of at least four and a block start for injection.')
    sites = tuple(site for site in product(range(side), repeat=3) if sum(site) % 2 == 0)
    clock_errors = {site: 0 for site in sites}
    if not offsets.keys() <= clock_errors.keys():
        raise ValueError('Each injected offset must address a site in the periodic lattice.')
    repairs_by_block = []
    for start in starts:
        if start == inject_at:
            clock_errors.update(offsets)
        samples: dict[Direction, list[PhaseWord]] = {site: [] for site in sites}
        end = start + BLOCK_TICKS - 1
        for phase, axis in SLOTS.items():
            if not start <= phase < end:
                continue
            registers = {
                (site, direction): PhaseWord(phase, (phase + clock_errors[site]) % PERIOD)
                for site in sites for direction in (axis, opposite(axis))
            }
            for (site, _), stamp in swap_axis(registers, axis, side).items():
                samples[site].append(stamp)
        repairs = phase_corrections(samples, clock_errors, end)
        for repair in repairs:
            clock_errors[repair.relay] = repair.offset_after
        repairs_by_block.append(repairs)
    return tuple(repairs_by_block), {site: offset for site, offset in clock_errors.items() if offset}


def local_plaquette_refresh(
    offsets: dict[Direction, int], start: int,
    *, origin: Direction = ORIGIN, axes: tuple[Direction, Direction] = (R, S),
) -> tuple[tuple[Repair, ...], tuple[ControlLink, ...]]:
    """Exchange clock stamps on all four edges and compare at each corner.

    With at most one bad phase in the square, a corner can safely adopt
    the phase of its two neighbors when they agree. Each stamp originates
    at its sender, so none is forwarded within the refresh.
    """
    first, second = axes
    sites = (origin, neighbor(origin, first, None), neighbor(origin, second, None),
             neighbor(neighbor(origin, first, None), second, None))
    if len(set(sites)) != 4 or PORT_PHASES[first] == PORT_PHASES[second]:
        raise ValueError('The plaquette needs four corners and two distinct swap axes.')
    samples: dict[Direction, list[PhaseWord]] = {site: [] for site in sites}
    links = []
    for axis in axes:
        phase = PORT_PHASES[axis]
        tick = start + phase
        registers = {
            (site, direction): PhaseWord(tick, (phase + offsets.get(site, 0)) % PERIOD)
            for site in sites for direction in (axis, opposite(axis))
            if neighbor(site, direction, None) in samples
        }
        received = swap_axis(registers, SLOTS[phase], None)
        for site, direction in received:
            links.append(ControlLink(tick, site, direction))
            samples[site].append(received[site, direction])

    applied = max(link.tick for link in links) + 1
    repairs = []
    for site, (a, b) in samples.items():
        if a.at(applied) != b.at(applied):
            continue
        offset = offsets.get(site, 0)
        own_phase = (applied - start + offset) % PERIOD
        difference = Comparison(applied, own_phase, a.at(applied)).difference
        if difference:
            repairs.append(Repair(max(a.tick, b.tick), applied, site, site,
                                  difference, (offset + difference) % PERIOD))
    return tuple(repairs), tuple(sorted(links))


def send(
    source: Direction, direction: Direction, word: Word, earliest: int,
    links: list[ControlLink],
) -> tuple[int, Direction, Word]:
    """Swap the control field on an existing link slot."""
    phase = PORT_PHASES[direction]
    tick = earliest + (phase - earliest) % PERIOD
    link = ControlLink(tick, source, direction)
    if link in links:
        raise ValueError('Two control words need the same outgoing port slot.')
    links.append(link)
    receiver = neighbor(source, direction, None)
    incoming = receiver, opposite(direction)
    frame = swap_axis({(source, direction): word, incoming: None}, SLOTS[phase], None)
    received = frame[incoming]
    if received is None or frame[source, direction] is not None:
        raise ValueError('The control swap failed.')
    return tick, receiver, received


def probe(
    origin: Direction, routes: dict[str, tuple[Direction, Direction]],
    offsets: dict[Direction, int], start: int, links: list[ControlLink],
) -> tuple[Comparison, Direction]:
    """Send both paths with at most one hop per refresh."""
    arrivals = []
    for route in routes.values():
        site = origin
        word = PhaseWord(start, 0)
        earliest = start
        for hop, direction in enumerate(route):
            send_tick = earliest + (PORT_PHASES[direction] - earliest) % PERIOD
            offset = offsets.get(site, 0) if hop == 1 else 0
            word = PhaseWord(send_tick, (word.at(send_tick) + offset) % PERIOD)
            tick, site, word = send(site, direction, word, earliest, links)
            earliest = next_refresh(tick)
        arrivals.append((site, word))

    (site_a, a), (site_b, b) = arrivals
    if site_a != site_b:
        raise ValueError('The probe paths did not reach the same site.')
    latest = max(a.tick, b.tick)
    tick = latest + (COMPARE_PHASE - latest) % PERIOD
    return Comparison(tick, a.at(tick), b.at(tick)), site_a


def simulate_repair(relay: str, offset: int) -> Trial:
    offsets = {RELAYS[relay]: offset}
    links: list[ControlLink] = []

    def compare(start: int) -> tuple[Comparison, Comparison, Direction]:
        left, _ = probe(ORIGIN, ROUTES, offsets, start, links)
        right, report_site = probe(MEETING_SITE, ADJACENT_ROUTES, offsets, start, links)
        return left, right, report_site

    left, right, site = compare(0)
    # Return the adjacent comparison to the shared relay's meeting site.
    earliest = next_refresh(right.tick)
    report = right.difference
    for direction in map(opposite, reversed(ADJACENT_ROUTES['B'])):
        tick, site, report = send(site, direction, report, earliest, links)
        earliest = next_refresh(tick)
    if site != MEETING_SITE:
        raise ValueError('The comparison report missed its destination.')

    diagnosis = identify_relay(left.difference, report)
    if diagnosis.offset is None:
        raise ValueError('The comparison pair did not identify one faulty relay.')
    repair = None
    if diagnosis.relay is not None:
        target = RELAYS[diagnosis.relay]
        direction = next(port for port in PORTS if neighbor(site, port, None) == target)
        sent, receiver, adjustment = send(site, direction, -diagnosis.offset, earliest, links)
        applied = sent + 1  # Every existing swap slot is followed by an internal tick.
        if applied % PERIOD in SLOTS:
            raise ValueError('Repair would consume a port tick.')
        offsets[receiver] = (offsets.get(receiver, 0) + adjustment) % PERIOD
        repair = Repair(sent, applied, site, receiver, adjustment, offsets[receiver])
        earliest = next_refresh(applied)

    followups = []
    for _ in range(2):
        a, b, _ = compare(earliest)
        followups.append((a.difference, b.difference))
        earliest = next_refresh(max(a.tick, b.tick))
    return Trial((left.difference, right.difference), diagnosis.relay,
                 repair, tuple(followups), tuple(sorted(links)))


def propagation_rates(
    capacity: int, offset: int, repair: Repair, load: int, *, sample_at_port: bool = False,
    fault_start: int = 0,
) -> tuple[Fraction, Fraction, Fraction, bool]:
    """Measure two full offer rotations with the faulty relay as first receiver.

    The routed model freezes the local count at the boundary. The local
    repair model samples it at the booked data swap. Payloads remain frozen.
    Control words use a separate field on the shared swap, so they consume
    neither a data carrier nor a new service tick in this prototype.
    """
    after = ((repair.applied_tick // PERIOD + 1 + capacity - 1) // capacity) * capacity
    refreshes = after + capacity
    route = (load,) * (refreshes + 1)

    def receiver_reference(refresh: int, receiver: int) -> int:
        if receiver != 1:
            return 0
        sample = refresh * PERIOD + (DATA_PORT_PHASE if sample_at_port else 0)
        if sample < fault_start:
            return 0
        clock_error = offset if sample < repair.applied_tick else repair.offset_after
        return (sample + clock_error) // PERIOD - refresh

    baseline = simulate_reference(route, refreshes, capacity, 0)
    faulty = simulate_reference(route, refreshes, capacity, 0, receiver_reference=receiver_reference)
    baseline_rate = Fraction(sum(tick < capacity * PERIOD for tick in baseline), capacity)
    fault_rate = Fraction(sum(tick < capacity * PERIOD for tick in faulty), capacity)
    recovered_rate = Fraction(sum(tick >= after * PERIOD for tick in faulty), capacity)
    return baseline_rate, fault_rate, recovered_rate, baseline == faulty


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--relay', choices=RELAYS, default='B')
    parser.add_argument('--offset', type=int, choices=(-1, 1), default=1)
    parser.add_argument('--modes', type=int, default=16)
    path = parser.add_mutually_exclusive_group()
    path.add_argument('--routed', action='store_true', help='Use the earlier routed probe and correction.')
    path.add_argument('--single-plaquette', action='store_true', help='Use the earlier single local check.')
    parser.add_argument('--fault-phase', type=int, choices=(0, 14, 28), default=0,
                        help='Inject at the start of the selected 14-tick block.')
    args = parser.parse_args()
    if args.modes < 2:
        parser.error('Choose at least two modes.')

    print(f'Swap phases {tuple(SLOTS)} in each {PERIOD}-tick refresh')
    if args.routed:
        result = simulate_repair(args.relay, args.offset)
        repair = result.repair
        if repair is None:
            raise ValueError('The injected fault did not trigger a correction.')
        print(f'Initial comparisons {result.comparisons}, diagnosed relay {result.diagnosed_relay}')
        print(f'Correction sent at tick {repair.sent_tick}, applied at tick {repair.applied_tick}')
        print(f'Follow-up comparisons {result.followups}')
    elif args.single_plaquette:
        target = RELAYS[args.relay]
        origin, axes = (MEETING_SITE, (opposite(R), S)) if args.relay == 'C' else (ORIGIN, (R, S))
        repairs, links = local_plaquette_refresh({target: args.offset}, 0, origin=origin, axes=axes)
        if len(repairs) != 1 or repairs[0].relay != target:
            raise ValueError('The plaquette did not diagnose the injected relay.')
        (repair,) = repairs
        print(f'Last neighbor stamp received at tick {repair.sent_tick}, '
              f'relay {args.relay} corrected itself at tick {repair.applied_tick}.')
        checks = [local_plaquette_refresh({target: repair.offset_after}, start, origin=origin, axes=axes)[0]
                  for start in (PERIOD, 2 * PERIOD)]
        print(f'Control swap phases {tuple(sorted({link.tick for link in links}))}, '
              f'follow-up corrections {tuple(map(len, checks))}')
    else:
        target = RELAYS[args.relay]
        blocks, remaining = repair_blocks({target: args.offset}, 4, inject_at=args.fault_phase)
        repairs = tuple(repair for block in blocks for repair in block)
        if len(repairs) != 1 or repairs[0].relay != target or remaining:
            raise ValueError('The three-block schedule did not clear the injected fault.')
        (repair,) = repairs
        for index, block in enumerate(blocks, start=1):
            print(f'Tick {index * BLOCK_TICKS - 1}: {len(block)} phase corrections.')
        print(f'Tick {COMMIT_PHASE}: commit with {len(remaining)} remaining phase offsets.')
    print(f'Relay offset now {repair.offset_after}')
    print(f'{"Occupied":>8} {"Baseline":>10} {"First rotation":>14} {"Recovered":>10} {"Same hops/ticks":>16}')
    for load in range(args.modes + 1):
        baseline, fault, recovered, unchanged = propagation_rates(
            args.modes, args.offset, repair, load, sample_at_port=not args.routed,
            fault_start=args.fault_phase if not (args.routed or args.single_plaquette) else 0,
        )
        print(f'{load:>8} {str(baseline):>10} {str(fault):>14} {str(recovered):>10} {str(unchanged):>16}')


if __name__ == '__main__':
    main()
