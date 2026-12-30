"""Map a directed spatial exchange onto the 32 labelled service slots."""

from __future__ import annotations

import argparse
from collections.abc import Callable, Iterator
from itertools import combinations, permutations, product
from typing import NamedTuple

from pmk_cycle import IDLE_PHASES, PERIOD
from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import LINES, PORTS, opposite
from pmk_plaquette import PhaseWord, Repair
from pmk_swap_repair import BLOCK_TICKS, phase_corrections
from pmk_swap_schedule import COMMIT_PHASE, Port


AXIS_TICKS = BLOCK_TICKS // 2
STREAMS = tuple(product(range(2), repeat=2))
SLOTS = range(PERIOD)

# Shared-timestamp baseline. The search rotated all 32 service labels and
# 11 idle positions together through the 43 possible clock origins. It tried
# all 24 round-robin stream orders and kept the 11 rotations with an idle
# tick 42. Each axis had to fit in its own seven-tick block, with its two
# directions using the two class addresses of one sector/carrier pair.
# We used three pairs per sector and required each phase check to occupy
# the idle tick immediately after the fourth timestamp of its 14-tick block.
# There were 64 fits. We minimized the worst sector/class-address gap,
# then preferred a later final check and used enumeration order for ties.
# The sector/carrier pairing is a prototype convention.
#
# Measure                                                 Ticks
# Longest run of consecutive service ticks                     3
# Longest gap between consecutive service ticks                2
# Worst gap for either sector                                  3
# Worst gap for either class address                           4
#
# Runs and gaps include the wrap from one refresh to the next. The
# comparison is within balanced round-robin layouts.
SHARED_AXIS_PHASES = ((2, 5), (8, 10), (17, 14), (24, 26), (33, 30), (38, 36))

# Default layout with separate payload and timestamp services. The balanced
# rotation search found 24 fits using one axis per seven ticks. Each axis
# takes two distinct sector/carrier pairs, one for payload and one for stamps.
# Both lanes use three pairs per sector. The fourth stamp in each 14-tick
# block falls immediately before an idle check. All 24 fits had worst service
# gap five and last check at tick 38. Enumeration order selected this layout.
# Twelve service addresses carry payloads, twelve carry stamps, and eight
# have no gate yet. Tick 42 is the idle commit.
DEFAULT_DATA_PHASES = ((4, 5), (12, 13), (14, 16), (22, 24), (31, 32), (39, 40))
DEFAULT_TIMESTAMP_PHASES = ((1, 2), (9, 10), (17, 18), (25, 26), (28, 29), (36, 37))


class Service(NamedTuple):
    sector: int
    direction: int
    carrier: int


class Schedule(NamedTuple):
    idle: frozenset[int]
    services: dict[int, Service]
    transfers: dict[int, Direction]
    checks: tuple[int, ...]
    worst_gap: int
    timestamps: dict[int, Direction] | None = None


class Frame(NamedTuple):
    state: dict[Direction, int]
    arrivals: dict[Port, int]
    offsets: dict[Direction, int]
    repairs: tuple[Repair, ...]
    checks: tuple[int, ...]


def idle_masks() -> Iterator[frozenset[int]]:
    """Try balanced rotations with an idle commit, plus single-idle moves."""
    seen = set()
    for origin in sorted(IDLE_PHASES):
        balanced = frozenset((phase + COMMIT_PHASE - origin) % PERIOD for phase in IDLE_PHASES)
        yield balanced
        seen.add(balanced)
        for phase in sorted(balanced - {COMMIT_PHASE}):
            for shift in (-1, 1, -2, 2, -3, 3):
                moved = phase + shift
                if not 0 <= moved < COMMIT_PHASE or moved in balanced:
                    continue
                idle = (balanced - {phase}) | {moved}
                if idle in seen or any((tick + 1) % PERIOD in idle for tick in idle):
                    continue
                seen.add(idle)
                yield idle


def label_masks(
    masks: Iterator[frozenset[int]],
) -> Iterator[tuple[frozenset[int], dict[int, Service]]]:
    """Try all 24 stream orders starting at the first active tick of each mask."""
    for idle in masks:
        active = [phase for phase in SLOTS if phase not in idle]
        for order in permutations(STREAMS):
            yield idle, {phase: Service(*order[i % 4], i // 4) for i, phase in enumerate(active)}


def balanced_rotations() -> Iterator[tuple[frozenset[int], dict[int, Service]]]:
    """Rotate the idle mask and every service address together."""
    for idle, services in label_masks(iter((IDLE_PHASES,))):
        for shift in SLOTS:
            yield rotate_layout(idle, services, shift)


def rotate_layout(
    idle: frozenset[int], services: dict[int, Service], shift: int,
) -> tuple[frozenset[int], dict[int, Service]]:
    return (frozenset((phase + shift) % PERIOD for phase in idle),
            {phase: services[(phase - shift) % PERIOD]
             for phase in SLOTS if (phase - shift) % PERIOD in services})


def pinned_schedule(
    rotation: int, stream_order: tuple[tuple[int, int], ...], data_phases: tuple[tuple[int, int], ...],
    checks: tuple[int, ...], stamp_phases: tuple[tuple[int, int], ...] | None = None,
) -> Schedule:
    active = (phase for phase in SLOTS if phase not in IDLE_PHASES)
    original = {phase: Service(*stream_order[i % 4], i // 4)
                for i, phase in enumerate(active)}
    idle, services = rotate_layout(IDLE_PHASES, original, rotation)

    def ports_at(phases: tuple[tuple[int, int], ...]) -> dict[int, Direction]:
        return {phase: direction for axis, (a, b) in zip(LINES, phases, strict=True)
                for phase, direction in ((a, axis), (b, opposite(axis)))}

    timestamps = None if stamp_phases is None else ports_at(stamp_phases)
    return Schedule(idle, services, ports_at(data_phases), checks, worst_service_gap(services), timestamps)


def default_schedule() -> Schedule:
    return pinned_schedule(27, STREAMS, DEFAULT_DATA_PHASES, (11, 27, 38), DEFAULT_TIMESTAMP_PHASES)


def early_payload_schedule() -> Schedule:
    """Put payloads before tick 20 and use timestamp pickups for clock repair."""
    base = default_schedule()
    # The original mask has 15 service slots before tick 20. This layout
    # was first tested with four early stamps and 12 early payload slots.
    # Moving idle 7 to 40 and rotating the ordered labels by one service
    # gives eight complete early address pairs. Each lane still uses three
    # pairs from each sector. The worst sector/class gap rises from 5 to 6.
    # Tick 40 lies between idle ticks 38 and 42, avoiding consecutive idle
    # ticks. The timestamp bookings and the commit at tick 42 stay in place.
    idle = (base.idle - {7}) | {40}
    labels = tuple(base.services[phase] for phase in sorted(base.services))
    services = dict(zip((phase for phase in SLOTS if phase not in idle),
                        labels[1:] + labels[:1], strict=True))
    data = ((0, 1), (2, 4), (5, 6), (12, 13), (14, 16), (17, 18))
    stamps = ((7, 8), (9, 10), (22, 24), (25, 26), (28, 29), (36, 37))

    def ports_at(pairs: tuple[tuple[int, int], ...]) -> dict[int, Direction]:
        return {phase: direction for axis, (a, b) in zip(LINES, pairs, strict=True)
                for phase, direction in ((a, axis), (b, opposite(axis)))}

    return Schedule(idle, services, ports_at(data), (), worst_service_gap(services), ports_at(stamps))


def schedule_candidates(
    layouts: Iterator[tuple[frozenset[int], dict[int, Service]]], *, axes_in_seven_ticks: bool,
) -> Iterator[Schedule]:
    """Find spatial port mappings on the given labelled layouts.

    As a prototype mapping, assign opposite directions on an axis to the
    two class addresses of one sector/carrier pair. Each 14-tick block uses
    two axes, and the full set uses three pairs from each sector. The last
    transfer in each block must finish immediately before an idle check.
    """
    for idle, services in layouts:
        if COMMIT_PHASE not in idle:
            continue
        yield from map_transfers(idle, services, axes_in_seven_ticks=axes_in_seven_ticks)


def map_transfers(
    idle: frozenset[int], services: dict[int, Service], *, axes_in_seven_ticks: bool,
) -> Iterator[Schedule]:
    by_address = {service: phase for phase, service in services.items()}
    eligible: list[list[tuple[int, int, int]]] = [[] for _ in range(3)]
    for sector, carrier in product(range(2), range(8)):
        a, b = (by_address[Service(sector, d, carrier)] for d in range(2))
        if a // BLOCK_TICKS == b // BLOCK_TICKS:
            eligible[a // BLOCK_TICKS].append((sector, a, b))

    block_choices = []
    for block, addresses in enumerate(eligible):
        pairs = []
        for first, second in combinations(addresses, 2):
            pair = tuple(sorted((first, second), key=lambda entry: min(entry[1:])))
            check = max(tick for _, a, b in pair for tick in (a, b)) + 1
            if (check not in idle or check == COMMIT_PHASE
                    or check // BLOCK_TICKS != block):
                continue
            if axes_in_seven_ticks and any(
                a // AXIS_TICKS != 2 * block + axis or b // AXIS_TICKS != 2 * block + axis
                for axis, (_, a, b) in enumerate(pair)
            ):
                continue
            pairs.append((pair, check))
        block_choices.append(sorted(pairs))

    worst = worst_service_gap(services)
    for blocks in product(*block_choices):
        pairs = tuple(entry for pair, _ in blocks for entry in pair)
        if sum(sector for sector, _, _ in pairs) != len(LINES) // 2:
            continue
        transfers = {phase: direction for axis, (_, a, b) in zip(LINES, pairs, strict=True)
                     for phase, direction in ((a, axis), (b, opposite(axis)))}
        yield Schedule(idle, services, transfers, tuple(check for _, check in blocks), worst)


def worst_service_gap(services: dict[int, Service]) -> int:
    gaps = []
    for axis, value in product(range(2), repeat=2):
        phases = sorted(phase for phase, service in services.items() if service[axis] == value)
        gaps.extend(b - a for a, b in zip(phases, phases[1:] + [phases[0] + PERIOD]))
    return max(gaps)


def find_schedule() -> Schedule:
    # Prefer the latest check before commit, then smaller channel service gaps.
    # A tie picks the first layout in the enumeration.
    return min(schedule_candidates(label_masks(idle_masks()), axes_in_seven_ticks=True),
               key=lambda schedule: (-schedule.checks[-1], schedule.worst_gap))


def separate_timestamp_schedules() -> Iterator[Schedule]:
    """Fit a data pair and a separate timestamp pair into each seven-tick block."""
    for idle, services in balanced_rotations():
        if COMMIT_PHASE not in idle:
            continue
        by_address = {service: phase for phase, service in services.items()}
        pairs: list[list[tuple[int, int, int]]] = [[] for _ in LINES]
        for sector, carrier in product(range(2), range(8)):
            a, b = (by_address[Service(sector, d, carrier)] for d in range(2))
            if a // AXIS_TICKS == b // AXIS_TICKS:
                pairs[a // AXIS_TICKS].append((sector, a, b))

        choices = []
        for block, addresses in enumerate(pairs):
            options = []
            for data, stamp in permutations(addresses, 2):
                check = max(stamp[1:]) + 1
                if block % 2 and (check not in idle or check == COMMIT_PHASE
                                  or check // BLOCK_TICKS != block // 2):
                    continue
                options.append((data, stamp))
            choices.append(options)

        for blocks in product(*choices):
            data, stamps = zip(*blocks, strict=True)
            # Keep the sector allocation balanced independently for the
            # payload and clock lanes. A phase is owned by at most one lane.
            if any(sum(sector for sector, _, _ in lane) != len(LINES) // 2
                   for lane in (data, stamps)):
                continue
            transfers, timestamps = (
                {phase: direction for axis, (_, a, b) in zip(LINES, lane, strict=True)
                 for phase, direction in ((a, axis), (b, opposite(axis)))}
                for lane in (data, stamps)
            )
            checks = tuple(max(a, b) + 1 for _, a, b in stamps[1::2])
            yield Schedule(idle, services, transfers, checks, worst_service_gap(services), timestamps)


def refresh(
    schedule: Schedule, published: dict[Direction, int], side: int,
    combine: Callable[[int, dict[Direction, int]], int],
    *, offsets: dict[Direction, int] | None = None, fault_phase: int = 0,
) -> Frame:
    """Run directed swaps, local clock checks, then the explicit state commit."""
    arrivals: dict[Port, int] = {}
    samples: dict[Direction, list[PhaseWord]] = {site: [] for site in published}
    clocks = dict.fromkeys(published, 0)
    repairs = []
    checks = []
    stamp_phases = []
    state = published
    timestamp_slots = schedule.transfers if schedule.timestamps is None else schedule.timestamps
    for phase in SLOTS:
        if offsets is not None and phase == fault_phase:
            clocks.update(offsets)
        data_direction = schedule.transfers.get(phase)
        stamp_direction = timestamp_slots.get(phase)
        direction = data_direction if data_direction is not None else stamp_direction
        if direction is not None:
            outgoing: dict[Direction, tuple[int | None, PhaseWord | None] | None] = {
                site: (word if data_direction is not None else None,
                       PhaseWord(phase, (phase + clocks[site]) % PERIOD) if stamp_direction is not None else None)
                for site, word in published.items()
            }
            incoming: dict[Direction, tuple[int | None, PhaseWord | None] | None] = dict.fromkeys(published)
            for site in published:
                receiver = neighbor(site, direction, side)
                outgoing[site], incoming[receiver] = incoming[receiver], outgoing[site]
            for receiver, message in incoming.items():
                if message is None:
                    raise ValueError('Directed swap did not reach every receiver.')
                word, stamp = message
                if word is not None:
                    arrivals[receiver, opposite(direction)] = word
                if stamp is not None:
                    samples[receiver].append(stamp)
            if stamp_direction is not None:
                stamp_phases.append(phase)
        if (phase in schedule.checks and phase in schedule.idle and phase != COMMIT_PHASE
                and len(stamp_phases) == 4 and stamp_phases[-1] == phase - 1):
            checks.append(phase)
            corrections = phase_corrections(samples, clocks, phase)
            for correction in corrections:
                clocks[correction.relay] = correction.offset_after
            repairs.extend(corrections)
            samples = {site: [] for site in published}
            stamp_phases.clear()
        if phase == COMMIT_PHASE:
            state = {site: combine(word, {port: arrivals[site, port] for port in PORTS})
                     for site, word in published.items()}
    return Frame(state, arrivals, {site: offset for site, offset in clocks.items() if offset},
                 tuple(repairs), tuple(checks))


def verify(schedule: Schedule, side: int = 4) -> tuple[int, int]:
    """Check staged forwarding and the configured plaquette behavior."""
    origin = (0, 0, 0)
    first, second = LINES[:2]
    relay = neighbor(origin, first, side)
    target = neighbor(relay, second, side)
    initial = {site: int(site == origin) for site in product(range(side), repeat=3)
               if sum(site) % 2 == 0}

    def combine(_word: int, arrivals: dict[Direction, int]) -> int:
        if arrivals[opposite(first)] == 1:
            return 2
        if arrivals[opposite(second)] == 2:
            return 3
        return 0

    normal = refresh(schedule, initial, side, combine)
    fault = refresh(schedule, initial, side, combine, offsets={relay: -1}, fault_phase=28)
    forwarded = refresh(schedule, fault.state, side, combine)
    if (normal.checks != schedule.checks or fault.checks != schedule.checks or fault.state != normal.state
            or fault.arrivals[relay, opposite(first)] != 1
            or fault.arrivals[target, opposite(second)] != 0
            or forwarded.arrivals[target, opposite(second)] != 2 or forwarded.state[target] != 3):
        raise ValueError('The commit boundary or the scheduled checks failed.')
    if schedule.checks:
        if (fault.offsets or len(fault.repairs) != 1
                or fault.repairs[0].applied_tick != schedule.checks[-1]
                or fault.repairs[0].relay != relay):
            raise ValueError('The final phase check did not repair the relay.')
    elif fault.repairs or fault.offsets != {relay: -1}:
        raise ValueError('A phase repair ran without a scheduled check.')
    phase = next(phase for phase, direction in schedule.transfers.items() if direction == second)
    return phase, PERIOD + phase


def verify_fault_examples(schedule: Schedule) -> None:
    """Exercise the fault examples for one check and for the full refresh."""

    def square_step(phases: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(phases[i - 1] if phases[i - 1] == phases[(i + 1) % 4] else phase
                     for i, phase in enumerate(phases))

    # Under the two-neighbor rule, adjacent faults make every corner see a
    # disagreement. With opposite faults, both faulty corners copy the
    # healthy phase while both healthy corners copy the faulty phase.
    if square_step((1, 1, 0, 0)) != (1, 1, 0, 0) or square_step((1, 0, 1, 0)) != (0, 1, 0, 1):
        raise ValueError('The two-neighbor square counterexamples failed.')

    side = 8
    sites = tuple(site for site in product(range(side), repeat=3) if sum(site) % 2 == 0)
    a, b = LINES[:2]
    directions = (a, opposite(a), b, opposite(b))

    def one_check(faults: set[Direction]) -> set[Direction]:
        offsets = {site: int(site in faults) for site in sites}
        samples = {site: [PhaseWord(0, offsets[neighbor(site, d, side)]) for d in directions]
                   for site in sites}
        for repair in phase_corrections(samples, offsets, 1):
            offsets[repair.relay] = repair.offset_after
        return {site for site, offset in offsets.items() if offset}

    # On the two-axis square grid, each endpoint of a finite faulty segment
    # gets at least three healthy votes. Removing the endpoints repeats the
    # argument until the segment is gone. A wrapped line has no endpoints.
    # Each faulty corner of a single square also has two faulty neighbors.
    # Neither fixed pattern supplies three healthy votes to a faulty node,
    # and the surrounding healthy nodes see fewer than three faulty votes.
    origin = (0, 0, 0)
    square = {origin, neighbor(origin, a, side), neighbor(origin, b, side), neighbor(a, b, side)}
    ring = {tuple(i * x % side for x in a) for i in range(side)}
    segment = {tuple(i * x % side for x in a) for i in range(5)}
    for expected in (3, 1, 0):
        segment = one_check(segment)
        if len(segment) != expected:
            raise ValueError('An open faulty line failed to heal from its ends.')
    if one_check(square) != square or one_check(ring) != ring:
        raise ValueError('A one-check fixed fault pattern unexpectedly changed.')

    side = 4
    words = {site: 0 for site in product(range(side), repeat=3) if sum(site) % 2 == 0}

    def remaining(faults: dict[Direction, int]) -> dict[Direction, int]:
        return refresh(schedule, words, side, lambda word, _: word, offsets=faults).offsets

    # These are exhaustive orientation checks on this test lattice.
    for a, b in combinations(LINES, 2):
        corners = {origin, neighbor(origin, a, side), neighbor(origin, b, side), neighbor(a, b, side)}
        if remaining(dict.fromkeys(corners, 1)):
            raise ValueError('The three-check schedule failed on a faulty plaquette.')
    for axis in LINES:
        ring = {tuple(i * x % side for x in axis) for i in range(side)}
        if remaining(dict.fromkeys(ring, 1)):
            raise ValueError('The three-check schedule failed on a faulty wrapped line.')

    # Slab invariant. The first two x layers span all y and z and are a tick
    # ahead. The healthy layers also have thickness at least two. A sampled
    # axis changes x by at most one, and among its +/- directions at most
    # one neighbor can be across the boundary. Thus at most two of the four
    # votes can disagree with the node's phase. Three votes are required.
    # Each check leaves the slab intact, so iterating all three cannot heal it.
    slab = {site: 1 for site in words if site[0] < 2}
    if remaining(slab) != slab:
        raise ValueError('The two-layer slab failed the fixed-pattern check.')


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    search = parser.add_mutually_exclusive_group()
    search.add_argument('--balanced-rotations', action='store_true',
                        help='Try all unchanged rotations of the balanced idle mask.')
    search.add_argument('--moved-idle-search', action='store_true',
                        help='Try moving one idle tick, prioritizing the last phase check.')
    search.add_argument('--separate-timestamps', action='store_true',
                        help='Search for three checks with timestamp-only services.')
    search.add_argument('--shared-timestamps', action='store_true',
                        help='Run the earlier layout that sends timestamps with payloads.')
    search.add_argument('--early-payload', action='store_true',
                        help='Run the layout with all payload slots before tick 20.')
    args = parser.parse_args()
    if args.balanced_rotations:
        masks = tuple(frozenset((phase + shift) % PERIOD for phase in IDLE_PHASES)
                      for shift in SLOTS)
        strict = list(schedule_candidates(balanced_rotations(), axes_in_seven_ticks=True))
        flexible = list(schedule_candidates(balanced_rotations(), axes_in_seven_ticks=False))
        print(f'{len(masks)} rotations, {sum(COMMIT_PHASE in idle for idle in masks)} with an idle commit')
        print(f'{len(strict)} layouts with one axis per seven ticks, '
              f'{len(flexible)} with two axes per 14 ticks')
        if not flexible:
            return
        schedule = min(strict or flexible, key=lambda candidate: (candidate.worst_gap, -candidate.checks[-1]))
    elif args.moved_idle_search:
        schedule = find_schedule()
    elif args.separate_timestamps:
        candidates = list(separate_timestamp_schedules())
        print(f'{len(candidates)} layouts with separate timestamp services')
        schedule = min(candidates, key=lambda candidate: (candidate.worst_gap, -candidate.checks[-1]))
    elif args.shared_timestamps:
        schedule = pinned_schedule(39, ((0, 0), (1, 1), (0, 1), (1, 0)),
                                   SHARED_AXIS_PHASES, (11, 27, 39))
    elif args.early_payload:
        schedule = early_payload_schedule()
    else:
        schedule = default_schedule()
    blocked, forwarded = verify(schedule)
    print(f'Idle phases: {sorted(schedule.idle)}')
    print(f'Phase checks: {schedule.checks}')
    print(f'Worst sector/direction service gap: {schedule.worst_gap}')
    print('Tick  Sector  Class address  Carrier  Spatial direction / local operation')
    for phase in SLOTS:
        service = schedule.services.get(phase)
        fields = ('-' * 6, '-' * 13, '-' * 7) if service is None else service
        operation = schedule.transfers.get(phase)
        if schedule.timestamps is not None and phase in schedule.timestamps:
            operation = f'timestamp {schedule.timestamps[phase]}'
        if phase in schedule.checks:
            operation = 'phase check'
        if phase == COMMIT_PHASE:
            operation = 'state commit'
        if operation is None and service is not None:
            operation = 'service address only'
        print(f'{phase:>4}  {fields[0]:>6}  {fields[1]:>13}  {fields[2]:>7}  '
              f'{str(operation) if operation is not None else ""}')
    print(f'Two-hop probe blocked at tick {blocked}, forwarded at tick {forwarded}.')
    if schedule.checks:
        print(f'Injected one-tick offset at tick 28, repaired at tick {schedule.checks[-1]} before commit.')
    if schedule.checks and schedule.timestamps is not None:
        verify_fault_examples(schedule)
        print('Fault examples verified. Three checks clear the 15 faulty squares and six wrapped lines. '
              'The two-layer slab persists.')


if __name__ == '__main__':
    main()
