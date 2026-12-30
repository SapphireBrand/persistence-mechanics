"""Compare packet-refreshes of backlog on a common slab clock trace."""

from __future__ import annotations

import argparse
from itertools import product
from typing import NamedTuple

from pmk_cycle import PERIOD
from pmk_duplex_schedule import Direction
from pmk_packet_integrity import Packet
from pmk_persistent_clock import simulate as repair_clocks
from pmk_persistent_ports import RouteTraffic, SIDE
from pmk_serial_service import Schedule, default_schedule, early_payload_schedule


PACKETS_PER_ROUTE = 32

# Phase-zero reference results with wait-and-recheck enabled.
# Four two-hop routes on a 32-node lattice release one packet each per
# refresh for 32 refreshes. Measure backlog at the end of each of 512
# refreshes. Both port policies share each clock trace. The synchronized
# baseline is 2,112 packet-refreshes for 128 delivered packets.
#
# Offset  Slab normal  Median agreement  Median extra backlog
#                       (ticks)           exact       persistent
#    1         x             2426.5           3648           46.5
#    1         y             2460             3712           36.5
#    1         z             2423.5           3968           42
#   21         x               88.5            320           96
#   21         y               88.5            256           96
#   21         z               91              320           96
#
# Each row includes both signs, eight seeds per sign. The 1-tick cases
# agreed in 1,724–3,510 ticks and the 21-tick cases in 88–91 ticks. All
# packets arrived in FIFO order and intact. No commit was skipped, and
# the minimum gap between local tick-42 commits was 43 ticks.
# With correction disabled, exact-tick ports deliver nothing across a
# slab during the run. Persistent ports deliver all 128, with excess
# backlog 0 for +1 and 64 for -1 or either sign of the 21-tick fault.
#
# Across all 43 injection phases, subtract each orientation's synchronized
# backlog at the same phase. The median excess for recovering slabs is:
#
# Offset      Exact (x, y, z)       Persistent (x, y, z)
#    1       3312, 3168, 3584               0,  0, 0
#   21        256,  256,  256               0, 64, 0
#
# For 21-tick faults, y adds 64 packet-refreshes more on average than x
# or z with persistent ports. The same difference occurs in fixed slabs
# with repair disabled, so phase repair is not required for the effect.
# The phase sweep preserved all packets and every tick-42 commit during
# recovery, with at least 43 ticks between commits at each node.
#
# With --early-payload, the 21-tick sweep gives median excess backlog 0
# for persistent ports on every axis. The means for x/y/z are 31.233,
# 31.209, and 31.256 packet-refreshes. The fixed slabs average 0 on all
# three axes. Exact-tick ports have median excess 256 on each axis.


class Backlog(NamedTuple):
    area: int
    delivered: int


class ComparisonRun(NamedTuple):
    exact: Backlog
    persistent: Backlog
    agreed: bool | None
    skipped_commits: int
    waiting_at_skip: tuple[int, int]
    minimum_commit_gap: int | None
    pauses: int
    agreement_tick: int | None


def routes_for_axis(axis: int) -> tuple[tuple[Direction, ...], ...]:
    # Two routes in each direction with disjoint carriers. Rotate the same
    # geometry for y and z. Each route crosses the slab boundary on hop one.
    base = tuple(
        tuple((x, (x + shift) % SIDE, z) for x in xs)
        for xs, z in (((1, 2, 3), 0), ((2, 1, 0), 2))
        for shift in (0, 2)
    )
    return tuple(tuple(tuple(site[(i - axis) % 3] for i in range(3)) for site in route)
                 for route in base)


def compare(
    axis: int, offset: int, refreshes: int, seed: int | None, *, after_commit: bool = False,
    wait: bool | None = None, initial_phase: int = 0, schedule: Schedule | None = None,
) -> ComparisonRun:
    if schedule is None:
        schedule = default_schedule()
    sites = tuple(site for site in product(range(SIDE), repeat=3) if sum(site) % 2 == 0)
    indices = {site: i for i, site in enumerate(sites)}
    routes = routes_for_axis(axis)
    route_indices = tuple(tuple(indices[site] for site in route) for route in routes)
    packets = tuple(tuple(Packet(f'{r}:{i}', bytes((i, r, 255 - i)), route)
                          for i in range(PACKETS_PER_ROUTE)) for r, route in enumerate(routes))
    traffic = tuple(tuple(RouteTraffic(route, PACKETS_PER_ROUTE, persistent=persistent, schedule=schedule)
                          for route in routes) for persistent in (False, True))
    faults = {site: (initial_phase + (offset if site[axis] < 2 else 0)) % PERIOD for site in sites}
    released = 0
    drained = False
    areas = [0, 0]
    waiting_at_skip = [0, 0]

    def record_skip(site: int) -> None:
        for variant, models in enumerate(traffic):
            for model, route in zip(models, route_indices, strict=True):
                if site in route:
                    waiting_at_skip[variant] += len(model.staged[route.index(site)])

    def observe(tick: int, offsets: tuple[int, ...], held: frozenset[int] = frozenset()) -> None:
        nonlocal released, drained
        if drained:
            return
        cycle, phase = divmod(tick, PERIOD)
        # Keep release times fixed in elapsed time and match the synchronized
        # control to the injection phase of the healthy nodes.
        if phase == 0 and cycle < PACKETS_PER_ROUTE:
            for variant in traffic:
                for model, stream in zip(variant, packets, strict=True):
                    model.release(stream[cycle])
            released += len(routes)
        phases = tuple(tuple((tick + offsets[i]) % PERIOD for i in route) for route in route_indices)
        held_by_route = tuple(frozenset(i for i, site in enumerate(route) if site in held)
                              for route in route_indices)
        for variant, models in enumerate(traffic):
            for model, local, local_holds in zip(models, phases, held_by_route, strict=True):
                if len(model.committed[-1]) < PACKETS_PER_ROUTE:
                    model.tick(tick, local, held=local_holds)
            if phase == PERIOD - 1:
                areas[variant] += released - sum(len(model.committed[-1]) for model in models)
        if phase == PERIOD - 1 and released == len(routes) * PACKETS_PER_ROUTE:
            drained = all(len(model.committed[-1]) == PACKETS_PER_ROUTE
                          for models in traffic for model in models)

    if seed is None:
        start, offsets = 0, tuple(faults.get(site, 0) for site in sites)
        agreed = None
        skipped_commits = 0
        minimum_gap, pauses, agreement_tick = None, 0, None
    else:
        clock = repair_clocks(SIDE, faults, seed, refreshes, on_tick_with_holds=observe,
                              after_commit=after_commit, wait=wait, on_skipped_commit=record_skip,
                              schedule=schedule)
        start, offsets = clock.ticks, clock.phases
        agreed = clock.agreed
        skipped_commits = clock.skipped_commits
        minimum_gap, pauses = clock.minimum_commit_gap, clock.pauses
        agreement_tick = clock.ticks if clock.agreed else None
    # After repair (or in a fixed slab) offsets are constant. Visit only
    # release, service, commit, and observation phases in those refreshes.
    observation_phases = {0, PERIOD - 1}
    for model, route in zip(traffic[0], route_indices, strict=True):
        for events, site in zip(model.event_phases, route, strict=True):
            observation_phases.update((phase - offsets[site]) % PERIOD for phase in events)
    first_cycle = start // PERIOD
    event_phases = sorted(observation_phases)
    for cycle in range(first_cycle, refreshes):
        if drained:
            break
        for phase in event_phases:
            tick = cycle * PERIOD + phase
            if tick >= start:
                observe(tick, offsets)

    outcomes = tuple(Backlog(area, sum(len(model.committed[-1]) for model in models))
                     for area, models in zip(areas, traffic, strict=True))
    if not all(model.released == list(stream) for variant in traffic
               for model, stream in zip(variant, packets, strict=True)):
        raise ValueError('The policies did not receive the same traffic.')
    for area, models in zip(areas, traffic, strict=True):
        from_arrivals = sum(
            model.commit_times.get((len(model.committed) - 1, packet), refreshes * PERIOD) // PERIOD - i
            for model in models for i, packet in enumerate(model.released)
        )
        if area != from_arrivals:
            raise ValueError('The backlog sum disagrees with the observed destination arrivals.')
    exact, persistent = outcomes
    return ComparisonRun(exact, persistent, agreed, skipped_commits, (waiting_at_skip[0], waiting_at_skip[1]),
                         minimum_gap, pauses, agreement_tick)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--axis', choices=('x', 'y', 'z'), action='append',
                        help='Select a slab normal. Defaults to all three.')
    parser.add_argument('--offset', type=int, action='append',
                        help='Select a slab offset magnitude. Defaults to 1 and 21, with both signs.')
    phases = parser.add_mutually_exclusive_group()
    phases.add_argument('--injection-phase', type=int, choices=range(PERIOD), action='append',
                        help='Select the initial phase of healthy nodes. Defaults to zero.')
    phases.add_argument('--all-injection-phases', action='store_true',
                        help='Run each of the 43 initial phases with its own synchronized baseline.')
    parser.add_argument('--early-payload', action='store_true',
                        help='Try the layout with all payload slots before tick 20.')
    parser.add_argument('--refreshes', type=int, default=512)
    parser.add_argument('--seeds', type=int, nargs='+', default=tuple(range(8)))
    timing = parser.add_mutually_exclusive_group()
    timing.add_argument('--after-commit', dest='correction', action='store_const', const='after_commit',
                        help='Compare with the older jump just after local tick 42.')
    timing.add_argument('--immediate', dest='correction', action='store_const', const='immediate',
                        help='Compare with the older immediate phase jump.')
    timing.add_argument('--wait-correction', dest='correction', action='store_const', const='wait',
                        help='Recheck the same peer before pausing (default).')
    parser.set_defaults(correction='wait')
    args = parser.parse_args()
    magnitudes = tuple(args.offset) if args.offset else (1, 21)
    if any(not 1 <= magnitude <= PERIOD // 2 for magnitude in magnitudes):
        parser.error(f'Choose an offset magnitude between 1 and {PERIOD // 2} ticks.')
    # A release can miss its first booked service at some injection phases.
    minimum_refreshes = 2 * PACKETS_PER_ROUTE + 1
    if args.refreshes < minimum_refreshes:
        parser.error(f'Use at least {minimum_refreshes} refreshes for the synchronized baseline to drain.')
    schedule = early_payload_schedule() if args.early_payload else default_schedule()
    for phase in range(PERIOD) if args.all_injection_phases else args.injection_phase or (0,):
        for axis_name in args.axis or 'xyz':
            run_axis(axis_name, magnitudes, args.refreshes, tuple(args.seeds), args.correction,
                     initial_phase=phase, schedule=schedule)


def run_axis(
    axis_name: str, magnitudes: tuple[int, ...], refreshes: int, seeds: tuple[int, ...], correction: str,
    *, initial_phase: int = 0, schedule: Schedule | None = None,
) -> None:
    axis = 'xyz'.index(axis_name)
    exact, persistent = compare(axis, 0, refreshes, None, initial_phase=initial_phase, schedule=schedule)[:2]
    if exact != persistent or exact.delivered != 4 * PACKETS_PER_ROUTE:
        raise ValueError('Synchronized transfers do not share a baseline.')
    label = f'{axis_name} phase {initial_phase}'
    print(f'{label} synchronized: {exact.area} packet-refreshes, {exact.delivered} delivered.', flush=True)
    for magnitude in magnitudes:
        for offset in (-magnitude, magnitude):
            a, b = compare(axis, offset, refreshes, None, initial_phase=initial_phase, schedule=schedule)[:2]
            print(f'{label} fixed slab {offset:+}: exact {a}, persistent {b}.', flush=True)
            for seed in seeds:
                run = compare(axis, offset, refreshes, seed, after_commit=correction == 'after_commit',
                              wait=correction == 'wait', initial_phase=initial_phase, schedule=schedule)
                print(f'{label} recovering slab {offset:+}, seed {seed}: exact {run.exact}, '
                      f'persistent {run.persistent}; clocks agreed {run.agreed}, '
                      f'agreement tick {run.agreement_tick}, skipped commits {run.skipped_commits}, '
                      f'packets staged at those skips {run.waiting_at_skip}, '
                      f'minimum commit gap {run.minimum_commit_gap}, pauses {run.pauses}.',
                      flush=True)


if __name__ == '__main__':
    main()
