"""Repair any finite box of relay phase offsets from its healthy exterior.

Two-step axial neighbors are the relays on opposite corners of a square.
Sweep each line along x using the previously aligned relay as a reference.
The probe and any correction travel on the existing duplex port ticks.
"""

from __future__ import annotations

import argparse
from itertools import product
from typing import NamedTuple

from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import opposite
from pmk_plaquette import Comparison, Handoff, PERIOD, Repair, next_refresh, send_correction, trace_plaquette


class RelayProbe(NamedTuple):
    comparison_site: Direction
    comparison: Comparison
    handoffs: tuple[Handoff, ...]


class RecoveryStep(NamedTuple):
    reference: Direction
    relay: Direction
    probe: RelayProbe
    repair: Repair | None


class RecoveryTrial(NamedTuple):
    steps: tuple[RecoveryStep, ...]
    remaining_offsets: dict[Direction, int]
    finished_tick: int


def probe_between(
    reference: Direction, relay: Direction, offsets: dict[Direction, int], start_tick: int,
) -> RelayProbe:
    """Compare any two relays separated by two units along a coordinate axis."""
    displacement = tuple(b - a for a, b in zip(reference, relay, strict=True))
    if sum(map(abs, displacement)) != 2 or max(map(abs, displacement)) != 2:
        raise ValueError('the relays must be separated by a two-unit axial step')
    axis = next(i for i, step in enumerate(displacement) if step)
    perpendicular = (axis + 1) % 3
    sign = displacement[axis] // 2
    r = tuple(-sign if i == axis else int(i == perpendicular) for i in range(3))
    s = tuple(sign if i == axis else int(i == perpendicular) for i in range(3))
    origin = neighbor(reference, opposite(r), None)
    handoffs, _, comparison = trace_plaquette(
        origin, {'A': (r, s), 'B': (s, r)}, offsets, start_tick=start_tick, side=None,
    )
    return RelayProbe(neighbor(reference, s, None), comparison, tuple(handoffs))


# Reachability and recovery proof for a finite region of phase faults.
# Assume the exterior of the box is healthy, the port schedule still runs,
# and the phase offsets stay fixed until corrected.
#
# For any signed coordinate unit d, choose a perpendicular coordinate unit p.
# Set r = p - d and s = p + d. Both are valid spatial port directions. Starting
# at u - r, the route r then s passes through u, and s then r passes through
# u + 2d. Both end at u + s. Each direction is booked once every 43 ticks, so
# both probes reach a comparison slot in finite time. The measured difference
# is offset(u + 2d) - offset(u) modulo 43. The meeting site can send its
# negative to u + 2d along -r on the next booked tick for that direction.
#
# For each line of fixed y and z, start at the healthy site two units before
# the first lattice site in the box. If the current reference u is healthy,
# subtracting the measured difference makes the next site u + 2d healthy too.
# A zero difference already establishes alignment. By induction the sweep
# reaches and aligns every site on the line. Every lattice site in the box
# belongs to one of these lines, and every finite fault set fits in such a
# box. Running each probe and correction before starting the next avoids
# port conflicts while using the existing 12-port schedule.
def recover_box(
    lower: Direction, upper: Direction, fault_offsets: dict[Direction, int], *, start_tick: int = 0,
) -> RecoveryTrial:
    """Sweep the box inclusively, with test offsets confined to its interior."""
    if any(lo > hi for lo, hi in zip(lower, upper, strict=True)):
        raise ValueError('each upper bound must be at least its lower bound')
    if start_tick < 0 or start_tick % PERIOD:
        raise ValueError('start the recovery at a refresh boundary')
    for site in fault_offsets:
        if sum(site) % 2 or not all(lo <= x <= hi for lo, x, hi in zip(lower, site, upper, strict=True)):
            raise ValueError('each test offset must be at a lattice site inside the box')

    offsets = {site: value % PERIOD for site, value in fault_offsets.items() if value % PERIOD}
    steps: list[RecoveryStep] = []
    ready = start_tick
    for y, z in product(range(lower[1], upper[1] + 1), range(lower[2], upper[2] + 1)):
        first_x = lower[0] + (lower[0] + y + z) % 2
        reference = (first_x - 2, y, z)  # Trusted exterior of this line.
        for x in range(first_x, upper[0] + 1, 2):
            relay = (x, y, z)
            probe = probe_between(reference, relay, offsets, start_tick)
            difference = probe.comparison.difference
            ready = probe.comparison.tick
            repair = None
            if difference:
                repair = send_correction(probe.comparison_site, relay, -difference,
                                         ready, offsets.get(relay, 0), side=None)
                offsets[relay] = repair.offset_after
                ready = repair.applied_tick
            steps.append(RecoveryStep(reference, relay, probe, repair))
            reference = relay
            start_tick = next_refresh(ready)
    return RecoveryTrial(tuple(steps), {site: value for site, value in offsets.items() if value}, ready)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--size', type=int, default=6, help='side length of the failed cube')
    parser.add_argument('--offset', type=int, default=1, help='phase offset at every site in the cube')
    args = parser.parse_args()
    if args.size < 1:
        parser.error('The cube side length must be positive.')
    injected = {site: args.offset for site in product(range(args.size), repeat=3) if sum(site) % 2 == 0}
    trial = recover_box((0, 0, 0), (args.size - 1,) * 3, injected)
    repairs = sum(step.repair is not None for step in trial.steps)
    print(f'Probed {len(trial.steps)} relays and applied {repairs} corrections by tick {trial.finished_tick}.')
    print(f'Remaining phase offsets {len(trial.remaining_offsets)}.')


if __name__ == '__main__':
    main()
