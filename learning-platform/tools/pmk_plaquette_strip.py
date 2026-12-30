"""Diagnose and repair two relay offsets using four neighboring squares.

The five relays share a reference phase when healthy. Each square
compares two neighboring relays. Reports and corrections use the same
duplex port slots as the probes.
"""

from __future__ import annotations

import argparse
from collections import Counter
from typing import NamedTuple

from pmk_duplex_schedule import Direction, neighbor, refresh_port_pair
from pmk_link_schedule import opposite
from pmk_plaquette import (
    ADJACENT_ROUTES, PERIOD, R, ROUTES, S, Comparison, next_refresh, send_value, trace_plaquette,
)


SIDE = 8
STRIP_ORIGIN = (0, 4, 0)
NAMES = ('A', 'B', 'C', 'D', 'E')
SQUARE_BASES = tuple(neighbor(STRIP_ORIGIN, tuple(i * step for step in S), SIDE)
                     for i in range(len(NAMES)))
RELAYS = {
    name: base if i % 2 else neighbor(base, R, SIDE)
    for i, (name, base) in enumerate(zip(NAMES, SQUARE_BASES, strict=True))
}
HUB = SQUARE_BASES[2]
BACK_R, BACK_S = opposite(R), opposite(S)
REPORT_PATHS = ((BACK_R, S), (), (BACK_R, BACK_S), (BACK_S, BACK_S))
CORRECTION_PATHS = dict(zip(NAMES, ((BACK_S, BACK_S, R), (BACK_S,), (R,), (S,), (S, S, R)),
                            strict=True))


class MessageHop(NamedTuple):
    kind: str
    tick: int
    sender: Direction
    receiver: Direction


class Trial(NamedTuple):
    readings: tuple[int, ...]
    diagnosed_tick: int
    offsets: dict[str, int]
    applications: dict[str, int]
    checks: tuple[tuple[int, tuple[int, ...]], ...]
    message_hops: tuple[MessageHop, ...]


def infer_offsets(differences: tuple[int, ...]) -> dict[str, int]:
    """Reconstruct relative phases and use the shared majority as reference."""
    if len(differences) != len(NAMES) - 1:
        raise ValueError('expected one comparison for each adjacent relay pair')
    relative = [0]
    for difference in differences:
        relative.append((relative[-1] + difference) % PERIOD)
    baseline, agreement = Counter(relative).most_common(1)[0]
    if agreement <= len(NAMES) // 2:
        raise ValueError('no majority phase identifies at most two faulty relays')
    half = PERIOD // 2
    return {name: (phase - baseline + half) % PERIOD - half
            for name, phase in zip(NAMES, relative, strict=True) if phase != baseline}


def probe_strip(offsets: dict[Direction, int], start: int) -> list[tuple[Direction, Comparison]]:
    """Run edge-sharing squares together and return their sites and reports."""
    writes: set[tuple[int, Direction]] = set()
    reads: set[tuple[int, Direction]] = set()
    reports = []
    for i, base in enumerate(SQUARE_BASES[:-1]):
        origin = neighbor(base, R, SIDE) if i % 2 else base
        routes = ADJACENT_ROUTES if i % 2 else ROUTES
        hops, _, comparison = trace_plaquette(origin, routes, offsets, start_tick=start, side=SIDE)
        for hop in hops:
            write, read = (hop.tick, hop.sender), (hop.tick, hop.receiver)
            if write in writes or read in reads:
                raise ValueError('two probes request the same port operation')
            writes.add(write)
            reads.add(read)
        reports.append((hops[-1].receiver, comparison))
    return reports


def send_path(
    site: Direction, path: tuple[Direction, ...], word: int, ready: int, *, kind: str,
    booked_writes: set[tuple[int, Direction]], traffic: list[MessageHop],
) -> tuple[Direction, int, int]:
    """Forward a word through booked slots, advancing time after each hop."""
    for direction in path:
        tick, destination, word = send_value(site, direction, word, ready, side=SIDE,
                                             booked_writes=booked_writes)
        traffic.append(MessageHop(kind, tick, site, destination))
        site, ready = destination, tick + 1
    return site, word, ready


def internal_tick(ready: int) -> int:
    return next(tick for tick in range(ready, ready + PERIOD) if refresh_port_pair(tick) is None)


def repair_strip(injected: dict[str, int]) -> Trial:
    offsets = {RELAYS[name]: value for name, value in injected.items()}
    booked_writes: set[tuple[int, Direction]] = set()
    traffic: list[MessageHop] = []
    readings = []
    ready = 0
    for (site, comparison), path in zip(probe_strip(offsets, 0), REPORT_PATHS, strict=True):
        destination, word, arrival = send_path(site, path, comparison.difference, comparison.tick + 1,
                                              kind='report', booked_writes=booked_writes, traffic=traffic)
        if destination != HUB:
            raise ValueError('a comparison report missed the diagnosis site')
        readings.append(word)
        ready = max(ready, arrival)
    diagnosed = internal_tick(ready)
    inferred = infer_offsets(tuple(readings))

    applications = {}
    for name, offset in inferred.items():
        destination, adjustment, arrival = send_path(
            HUB, CORRECTION_PATHS[name], -offset, diagnosed + 1, kind='correction',
            booked_writes=booked_writes, traffic=traffic,
        )
        if destination != RELAYS[name]:
            raise ValueError('a correction missed its addressed relay')
        applications[name] = internal_tick(arrival)
        offsets[destination] = (offsets.get(destination, 0) + adjustment) % PERIOD

    ready = max(applications.values(), default=diagnosed)
    checks = []
    for _ in range(2):
        reports = probe_strip(offsets, next_refresh(ready))
        ready = max(report.tick for _, report in reports)
        checks.append((ready, tuple(report.difference for _, report in reports)))
    return Trial(tuple(readings), diagnosed, inferred, applications, tuple(checks), tuple(traffic))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--relays', nargs=2, choices=NAMES, default=('A', 'B'))
    parser.add_argument('--offsets', nargs=2, type=int, default=(1, 1))
    args = parser.parse_args()
    if args.relays[0] == args.relays[1]:
        parser.error('Choose two distinct relays.')
    trial = repair_strip(dict(zip(args.relays, args.offsets, strict=True)))
    print(f'Four comparisons (B-A, C-B, D-C, E-D) {trial.readings}')
    print(f'Tick {trial.diagnosed_tick}, inferred offsets {trial.offsets}')
    for name, tick in trial.applications.items():
        print(f'Tick {tick}, relay {name} applied {-trial.offsets[name]:+d}')
    for tick, differences in trial.checks:
        print(f'Tick {tick}, follow-up comparisons {differences}')


if __name__ == '__main__':
    main()
