"""Test deterministic first-miss listening with independently clocked ports."""

from __future__ import annotations

import argparse
from collections import Counter
from collections.abc import Callable
from itertools import product
from math import cos, tau
from random import Random
from typing import NamedTuple

from pmk_cycle import PERIOD
from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import LINES, opposite
from pmk_serial_service import default_schedule
from pmk_shifted_ports import LinkBits


PHASE_PROBABILITIES = tuple((1 - cos(tau * phase / PERIOD)) / 2 for phase in range(PERIOD))


class Listening(NamedTuple):
    port: Direction
    remaining: int


class Result(NamedTuple):
    elapsed: int
    agreed: bool
    period: int | None
    phases: tuple[tuple[int, int], ...]
    attempts: int
    phase_changes: int
    changes_away_from_zero: int


def simulate(
    faults: dict[Direction, int], side: int = 4, refreshes: int = 60,
    *, on_tick: Callable[[int, dict[Direction, int]], None] | None = None, seed: int | None = None,
    listen_any_neighbor: bool = False,
) -> Result:
    """Adopt the first live stamp heard, trying a new port every 43 ticks.

    A normal node checks pickup and receipt at the first timestamp service
    on each axis. Two misses enter listening mode on that incoming port.
    Listening overrides the receive slot only. Every node keeps transmitting
    live stamps at its normal local send slots, including while listening.
    Links deliver in the same tick, and corrections apply after exchange.
    The initial zero phase is used for reporting only.
    A seed enables the stochastic rule. One-sided misses select their own
    link, two misses randomly select either side, and pickup only changes
    phase when the cosine trial succeeds. The old rule runs without a seed.
    With listen_any_neighbor, either kind of miss selects uniformly from
    all twelve neighbor ports instead.
    A tick observer receives the local phases before exchange. Deterministic
    trials with an observer run the full duration to exercise forwarding.
    """
    if side < 4 or side % 2 or refreshes < 1:
        raise ValueError('Choose an even side of at least four and a positive duration.')
    sites = tuple(site for site in product(range(side), repeat=3) if sum(site) % 2 == 0)
    if not faults.keys() <= set(sites):
        raise ValueError('Faults must be at sites within the periodic lattice.')
    offsets = {site: faults.get(site, 0) % PERIOD for site in sites}
    schedule = default_schedule()
    slots = schedule.timestamps
    if slots is None:
        raise ValueError('Recovery needs the schedule with separate timestamp services.')
    decision_slots = set()
    seen_axes = set()
    for phase, direction in sorted(slots.items()):
        axis = frozenset((direction, opposite(direction)))
        if axis not in seen_axes:
            decision_slots.add(phase)
            seen_axes.add(axis)
    ports = tuple(opposite(slots[phase]) for phase in sorted(decision_slots))
    next_port = dict(zip(ports, ports[1:] + ports[:1], strict=True))
    all_ports = tuple(slots[phase] for phase in sorted(slots))
    link_targets = {(site, phase): (neighbor(site, direction, side), opposite(direction))
                    for site in sites for phase, direction in slots.items()}
    rng = Random(seed) if seed is not None else None
    listeners: dict[Direction, Listening] = {}
    snapshots = {}
    attempts = changes = away = 0

    def result(elapsed: int, *, agreed: bool = False, period: int | None = None) -> Result:
        half = PERIOD // 2
        signed = ((offset + half) % PERIOD - half for offset in offsets.values())
        return Result(elapsed, agreed, period, tuple(sorted(Counter(signed).items())), attempts, changes, away)

    for tick in range(refreshes * PERIOD + 1):
        if ((rng is not None or (on_tick is None and not listeners))
                and len(set(offsets.values())) == 1):
            return result(tick, agreed=True)
        if rng is None and on_tick is None and tick % PERIOD == 0:
            snapshot = (tuple(offsets.values()), tuple(listeners.get(site) for site in sites))
            if snapshot in snapshots:
                return result(tick, period=tick - snapshots[snapshot])
            snapshots[snapshot] = tick
        if tick == refreshes * PERIOD:
            break

        phases = {site: (tick + offset) % PERIOD for site, offset in offsets.items()}
        if on_tick is not None:
            on_tick(tick, phases)
        picked_up = set()
        received = {}
        for source, phase in phases.items():
            link = link_targets.get((source, phase))
            if link is None:
                continue
            target, receive_port = link
            listener = listeners.get(target)
            listening = (listener.port == receive_port if listener is not None
                         else phases[target] == phase)
            if listening:
                picked_up.add(source)
                received[target] = phase

        for site, phase in phases.items():
            listener = listeners.get(site)
            if listener is None:
                if phase not in decision_slots:
                    continue
                bits = LinkBits(site in received, site in picked_up)
                outgoing = slots[phase]
                incoming = opposite(outgoing)
                if rng is None:
                    if bits.received or bits.picked_up:
                        continue
                    port = incoming
                elif bits.received and bits.picked_up:
                    continue
                elif listen_any_neighbor:
                    port = rng.choice(all_ports)
                elif bits.received:
                    port = outgoing
                elif bits.picked_up:
                    port = incoming
                else:
                    port = rng.choice((incoming, outgoing))
                listeners[site] = Listening(port, PERIOD)
                attempts += 1
            elif site in received:
                offset = (received[site] - tick) % PERIOD
                delta = (offset - offsets[site]) % PERIOD
                if delta and (rng is None or rng.random() < PHASE_PROBABILITIES[delta]):
                    changes += 1
                    away += int(offsets[site] == 0)
                    offsets[site] = offset
                del listeners[site]
            elif listener.remaining == 1:
                port = (next_port[listener.port] if rng is None else
                        rng.choice(tuple(port for port in all_ports if port != listener.port)))
                listeners[site] = Listening(port, PERIOD)
                attempts += 1
            else:
                listeners[site] = Listening(listener.port, listener.remaining - 1)

    return result(refreshes * PERIOD, agreed=(rng is not None or not listeners) and len(set(offsets.values())) == 1)


def examples(side: int) -> dict[str, dict[Direction, int]]:
    sites = tuple(site for site in product(range(side), repeat=3) if sum(site) % 2 == 0)
    origin = (0, 0, 0)
    a, b = LINES[:2]
    ahead = neighbor(origin, a, side)
    behind = neighbor(origin, opposite(a), side)
    square = (origin, ahead, neighbor(origin, b, side), neighbor(ahead, b, side))
    ring = {tuple(i * x % side for x in a) for i in range(side)}
    cases = {
        'isolated lead': {origin: 1},
        'isolated lag': {origin: -1},
        'adjacent pair, same offset': {origin: 1, ahead: 1},
        'adjacent pair, opposite offsets': {origin: 1, ahead: -1},
        'two leads on opposite sides of a healthy node': {ahead: 1, behind: 1},
        'two lags on opposite sides of a healthy node': {ahead: -1, behind: -1},
        'plaquette corners': dict.fromkeys(square, 1),
        'wrapped line': dict.fromkeys(ring, 1),
        'one full layer': {site: 1 for site in sites if site[0] == 0},
        'two-layer slab': {site: 1 for site in sites if site[0] < 2},
        'two-layer slab, lagging': {site: -1 for site in sites if site[0] < 2},
        'entire lattice shifted': dict.fromkeys(sites, 1),
    }
    if side == 4:
        # These mixed-sign fault patterns reproduce two different failures
        # on the 32-site periodic lattice. The policy itself uses no randomness.
        cases['mixed faults that cycle'] = {
            (0, 0, 0): 1, (0, 0, 2): 1, (0, 1, 3): 1, (0, 3, 3): -1,
            (1, 3, 0): 1, (2, 0, 0): -1, (3, 0, 1): -1, (3, 2, 3): -1,
        }
        cases['mixed faults that spread to consensus'] = {
            (0, 2, 0): -1, (0, 3, 3): -1, (1, 0, 1): -1, (1, 1, 0): -1,
            (2, 0, 2): -1, (2, 1, 1): 1, (3, 1, 2): 1, (3, 3, 0): -1,
        }
    return cases


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--side', type=int, default=4)
    parser.add_argument('--refreshes', type=int, default=60)
    args = parser.parse_args()
    if args.side < 4 or args.side % 2 or args.refreshes < 1:
        parser.error('Choose an even side of at least four and a positive duration.')
    for name, faults in examples(args.side).items():
        result = simulate(faults, args.side, args.refreshes)
        if result.agreed:
            status = 'agreed'
        elif result.period is not None:
            status = f'repeating state, period {result.period}'
        else:
            status = 'still running at time limit'
        print(f'{name}: {status} at tick {result.elapsed}; phases {dict(result.phases)}; '
              f'listen attempts {result.attempts}, phase changes {result.phase_changes}, '
              f'changes away from original phase {result.changes_away_from_zero}')


if __name__ == '__main__':
    main()
