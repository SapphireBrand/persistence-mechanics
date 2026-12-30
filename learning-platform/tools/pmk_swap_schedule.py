"""Test two simultaneous bidirectional port swaps along a lattice axis.

Each site has 12 physical port registers. On an axis tick, the +direction
register swaps with its neighbor's -direction register, and vice versa.
Preparation copies classical readout words into clean outgoing registers.
"""

from __future__ import annotations

import argparse
from collections.abc import Callable, Mapping
from itertools import product
from typing import TypeVar

from pmk_duplex_schedule import Direction, neighbor
from pmk_cycle import PERIOD
from pmk_link_schedule import LINES, PORTS, opposite


Port = tuple[Direction, Direction]
Word = TypeVar('Word')
COMMIT_PHASE = PERIOD - 1
TickObserver = Callable[[int, Mapping[Direction, int], Mapping[Port, int]], None]


def service_slots(passes: int) -> dict[int, Direction]:
    if passes not in (1, 2):
        raise ValueError('Choose one or two passes per refresh.')
    axes = LINES * passes
    return {PERIOD * i // len(axes): axis for i, axis in enumerate(axes)}


def prepare_axis(
    state_words: dict[Direction, int], registers: dict[Port, int], axis: Direction,
) -> dict[Port, int]:
    """Copy each classical readout into two clean port registers using XOR."""
    prepared = registers.copy()
    for site, word in state_words.items():
        for direction in (axis, opposite(axis)):
            prepared[site, direction] ^= word
    return prepared


def swap_axis(
    registers: dict[Port, Word], axis: Direction, side: int | None,
) -> dict[Port, Word]:
    """Exchange the two facing port registers on each link of this axis."""
    directions = (axis, opposite(axis))
    return {
        (site, port): registers[neighbor(site, port, side), opposite(port)]
        if port in directions else word
        for (site, port), word in registers.items()
    }


def refresh_state(
    state_words: dict[Direction, int], side: int,
    combine: Callable[[int, dict[Direction, int]], int],
    *, observe: TickObserver | None = None,
) -> dict[Direction, int]:
    """Run the 43 ticks, optionally observing state and arrivals after each tick."""
    schedule = service_slots(1)
    registers = {(site, port): 0 for site in state_words for port in PORTS}
    committed = state_words
    for phase in range(PERIOD):
        axis = schedule.get(phase)
        if axis is not None:
            # Every port publishes the previous commit. Arrivals stay in the
            # port registers until the final tick, even if other axes open.
            registers = swap_axis(prepare_axis(committed, registers, axis), axis, side)
        if phase == COMMIT_PHASE:
            committed = {
                site: combine(word, {port: registers[site, port] for port in PORTS})
                for site, word in committed.items()
            }
        if observe is not None:
            observe(phase, committed, registers)
    return committed


def verify_commit(side: int) -> tuple[int, int, int]:
    """Check a two-hop packet whose second axis opens later in the same refresh."""
    schedule = service_slots(1)
    first, second = LINES[2:4]
    first_phase = next(phase for phase, axis in schedule.items() if axis == first)
    second_phase = next(phase for phase, axis in schedule.items() if axis == second)
    origin = (0, 0, 0)
    relay = neighbor(origin, first, side)
    target = neighbor(relay, second, side)
    relay_input = relay, opposite(first)
    target_input = target, opposite(second)
    initial = {site: int(site == origin) for site in product(range(side), repeat=3)
               if sum(site) % 2 == 0}

    def forward(_word: int, arrivals: dict[Direction, int]) -> int:
        if arrivals[opposite(first)] == 1:
            return 2
        if arrivals[opposite(second)] == 2:
            return 3
        return 0

    def run(state: dict[Direction, int]) -> tuple[dict[Direction, int], list[tuple[int, int, int, int]]]:
        trace: list[tuple[int, int, int, int]] = []

        def record(_phase: int, committed: Mapping[Direction, int], arrivals: Mapping[Port, int]) -> None:
            trace.append((arrivals[relay_input], committed[relay],
                          arrivals[target_input], committed[target]))

        return refresh_state(state, side, forward, observe=record), trace

    after_first, first_trace = run(initial)
    _, second_trace = run(after_first)
    if (first_trace[first_phase] != (1, 0, 0, 0)
            or first_trace[second_phase] != (1, 0, 0, 0)
            or first_trace[COMMIT_PHASE - 1] != (1, 0, 0, 0)
            or first_trace[COMMIT_PHASE] != (1, 2, 0, 0)
            or second_trace[second_phase - 1][2:] != (0, 0)
            or second_trace[second_phase][2:] != (2, 0)
            or second_trace[COMMIT_PHASE][2:] != (2, 3)):
        raise ValueError('The two-hop probe violated the refresh commit boundary.')
    return first_phase, second_phase, PERIOD + second_phase


def verify(side: int, passes: int) -> tuple[int, int]:
    if side < 4 or side % 2:
        raise ValueError('Choose an even periodic side length of at least 4.')
    schedule = service_slots(passes)
    sites = tuple(site for site in product(range(side), repeat=3) if sum(site) % 2 == 0)
    state_words = {site: i for i, site in enumerate(sites, start=1)}
    # Each pass starts with clean port registers and a frozen state readout.
    for _ in range(passes):
        registers = {(site, port): 0 for site in sites for port in PORTS}
        for axis in LINES:
            prepared = prepare_axis(state_words, registers, axis)
            received = swap_axis(prepared, axis, side)
            if swap_axis(received, axis, side) != prepared:
                raise ValueError('axis swap failed its inverse check')
            if prepare_axis(state_words, prepared, axis) != registers:
                raise ValueError('classical preparation failed its inverse check')
            registers = received
        expected = {(site, port): state_words[neighbor(site, port, side)]
                    for site in sites for port in PORTS}
        if registers != expected:
            raise ValueError('one or more ports received the wrong neighbor word')
    return len(sites), len(sites) * len(schedule)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--passes', type=int, choices=(1, 2), default=1)
    parser.add_argument('--verify-side', type=int, default=4)
    args = parser.parse_args()
    try:
        sites, swaps = verify(args.verify_side, args.passes)
        received, blocked, forwarded = verify_commit(args.verify_side)
    except ValueError as error:
        parser.error(str(error))
    schedule = service_slots(args.passes)
    print(f'{len(schedule)} axis ticks and {PERIOD - len(schedule)} internal ticks')
    print(f'Verified {swaps} reversible link swaps across {sites} sites.')
    for phase, axis in schedule.items():
        print(f'Phase {phase:2d} swaps on ports {axis} and {opposite(axis)}')
    print(f'Phase {COMMIT_PHASE} commits the next state.')
    print(f'One-pass route: received at tick {received}, second hop blocked at tick {blocked}, '
          f'forwarded at tick {forwarded}, destination committed at tick {PERIOD + COMMIT_PHASE}.')


if __name__ == '__main__':
    main()
