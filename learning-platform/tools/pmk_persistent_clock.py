"""Time cosine phase correction with persistent timestamp handshakes."""

from __future__ import annotations

import argparse
from collections.abc import Callable
from itertools import product
from random import Random
from typing import NamedTuple

from pmk_cycle import PERIOD
from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import opposite
from pmk_listening_recovery import PHASE_PROBABILITIES
from pmk_serial_service import Schedule, default_schedule
from pmk_swap_schedule import COMMIT_PHASE


class Trial(NamedTuple):
    ticks: int
    agreed: bool
    phases: tuple[int, ...]
    advances: int
    retards: int
    skipped_commits: int
    minimum_commit_gap: int | None
    pauses: int


def skips_commit(phase: int, adjustment: int) -> bool:
    """A forward jump omits the local phases between this tick and the next."""
    return 0 < (COMMIT_PHASE - phase) % PERIOD <= adjustment


def simulate(
    side: int, faults: dict[Direction, int], seed: int, refreshes: int,
    *, on_tick: Callable[[int, tuple[int, ...]], None] | None = None,
    after_commit: bool = False, on_skipped_commit: Callable[[int], None] | None = None,
    wait: bool | None = None,
    on_tick_with_holds: Callable[[int, tuple[int, ...], frozenset[int]], None] | None = None,
    schedule: Schedule | None = None,
) -> Trial:
    """Use the existing timestamp slots and hold both requests and offers.

    At a pickup the receiver compares both live clock phases. If several
    pickups disagree with it on the same tick, use one chosen uniformly.
    By default, an ahead receiver rechecks on a fresh pickup from the same
    peer, then suspends service for the measured lead. It resumes at the
    next unexecuted phase, preserving the tick-42 commit and a minimum
    refresh length of 43 ticks. A held clock cannot authorize a correction.

    For comparison, wait=False jumps after the current tick unless
    after_commit is set, which defers that jump until local tick 42.
    An optional observer sees the offsets before correction in lattice order.
    """
    if side < 4 or side % 2 or refreshes < 1:
        raise ValueError('Choose an even side of at least four and a positive duration.')
    if wait is None:
        wait = not after_commit
    if after_commit and wait:
        raise ValueError('Choose either a deferred jump or a clock pause.')
    sites = tuple(site for site in product(range(side), repeat=3) if sum(site) % 2 == 0)
    indices = {site: i for i, site in enumerate(sites)}
    if not faults.keys() <= indices.keys():
        raise ValueError('Every fault must be at a periodic lattice site.')
    if schedule is None:
        schedule = default_schedule()
    slots = schedule.timestamps
    if slots is None:
        raise ValueError('The phase test needs the separate timestamp slots.')

    directions = tuple(slots[phase] for phase in sorted(slots))
    edges = [(sender, indices[neighbor(site, d, side)])
             for sender, site in enumerate(sites) for d in directions]
    width = len(directions)
    outgoing = [[None] * PERIOD for _ in sites]
    incoming = [[None] * PERIOD for _ in sites]
    for site, coord in enumerate(sites):
        for port, phase in enumerate(sorted(slots)):
            peer = indices[neighbor(coord, opposite(directions[port]), side)]
            outgoing[site][phase] = site * width + port
            incoming[site][phase] = peer * width + port

    rng = Random(seed)
    offsets = [faults.get(site, 0) % PERIOD for site in sites]
    offers = [False] * len(edges)
    requests = [False] * len(edges)
    advances = retards = 0
    skipped_commits = 0
    pending: dict[int, int] = {}
    rechecks: dict[int, int] = {}
    holds: dict[int, int] = {}
    last_commits: dict[int, int] = {}
    minimum_gap = None
    pauses = 0

    for tick in range(refreshes * PERIOD):
        if not (pending or rechecks or holds) and len(set(offsets)) == 1:
            return Trial(tick, True, tuple(offsets), advances, retards, skipped_commits, minimum_gap, pauses)
        if on_tick is not None:
            on_tick(tick, tuple(offsets))
        if on_tick_with_holds is not None:
            on_tick_with_holds(tick, tuple(offsets), frozenset(holds))
        ready: set[int] = set()
        for site, offset in enumerate(offsets):
            if site in holds:
                continue
            phase = (tick + offset) % PERIOD
            if phase == COMMIT_PHASE:
                if site in last_commits:
                    gap = tick - last_commits[site]
                    minimum_gap = gap if minimum_gap is None else min(minimum_gap, gap)
                    if wait and gap < PERIOD:
                        raise ValueError('A paused clock committed before completing a full refresh.')
                last_commits[site] = tick
            tx, rx = outgoing[site][phase], incoming[site][phase]
            if tx is not None:
                offers[tx] = True
                if requests[tx]:
                    ready.add(tx)
            if rx is not None:
                requests[rx] = True
                if offers[rx]:
                    ready.add(rx)

        candidates: dict[int, list[int]] = {}
        checked: dict[int, int] = {}
        for edge in sorted(ready):
            offers[edge] = requests[edge] = False
            sender, receiver = edges[edge]
            if sender in holds or receiver in holds:
                continue
            # These are the offsets at pickup, not when either marker was
            # posted. The common pickup tick cancels in the difference.
            if rechecks.get(receiver) == sender:
                checked[receiver] = (offsets[receiver] - offsets[sender] + PERIOD // 2) % PERIOD - PERIOD // 2
            if offsets[sender] != offsets[receiver]:
                candidates.setdefault(receiver, []).append(sender)
        for receiver, peers in candidates.items():
            if receiver in pending or receiver in rechecks:
                continue
            peer = peers[0] if len(peers) == 1 else rng.choice(peers)
            phase = offsets[peer]
            delta = (phase - offsets[receiver]) % PERIOD
            distance = min(delta, PERIOD - delta)
            if delta == distance:
                advances += 1
                if wait:
                    continue
            else:
                retards += 1
            if rng.random() < PHASE_PROBABILITIES[distance]:
                if wait:
                    rechecks[receiver] = peer
                else:
                    pending[receiver] = phase
        for receiver, target in tuple(pending.items()):
            local_phase = (tick + offsets[receiver]) % PERIOD
            if after_commit and local_phase != COMMIT_PHASE:
                continue
            adjustment = (target - offsets[receiver] + PERIOD // 2) % PERIOD - PERIOD // 2
            if skips_commit(local_phase, adjustment):
                skipped_commits += 1
                if on_skipped_commit is not None:
                    on_skipped_commit(receiver)
            offsets[receiver] = target
            del pending[receiver]
        for receiver, duration in tuple(holds.items()):
            # No service happened on this tick. Offset cancels elapsed time
            # so the same unexecuted phase will be available on resume.
            offsets[receiver] = (offsets[receiver] - 1) % PERIOD
            if duration == 1:
                del holds[receiver]
            else:
                holds[receiver] = duration - 1
        for receiver, lead in checked.items():
            del rechecks[receiver]
            if lead > 0:
                holds[receiver] = lead
                pauses += 1
    return Trial(refreshes * PERIOD, not (pending or rechecks or holds) and len(set(offsets)) == 1,
                 tuple(offsets), advances, retards, skipped_commits, minimum_gap, pauses)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--axis', choices=('x', 'y', 'z'), default='x')
    parser.add_argument('--sign', type=int, choices=(-1, 1), default=1)
    parser.add_argument('--side', type=int, default=4)
    parser.add_argument('--seeds', type=int, nargs='+', default=tuple(range(32)))
    parser.add_argument('--refreshes', type=int, default=10000)
    timing = parser.add_mutually_exclusive_group()
    timing.add_argument('--immediate', action='store_true', help='Use the older immediate phase jump.')
    timing.add_argument('--after-commit', action='store_true', help='Use the older jump after local tick 42.')
    args = parser.parse_args()
    axis = 'xyz'.index(args.axis)
    faults = {site: args.sign for site in product(range(args.side), repeat=3)
              if sum(site) % 2 == 0 and site[axis] < 2}
    for seed in args.seeds:
        trial = simulate(args.side, faults, seed, args.refreshes, after_commit=args.after_commit,
                         wait=False if args.immediate else None)
        status = 'agreed' if trial.agreed else 'time limit'
        phase = (trial.phases[0] + PERIOD // 2) % PERIOD - PERIOD // 2
        print(f'{args.axis} {args.sign:+} seed {seed}: {status} at tick {trial.ticks}, '
              f'phase {phase:+}, proposals {trial.advances} advance / {trial.retards} retard',
              flush=True)


if __name__ == '__main__':
    main()
