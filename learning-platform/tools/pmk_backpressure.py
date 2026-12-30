"""Measure source-held propagation on the six-axis, 43-tick schedule.

Each accepted grant names the two carrier registers to exchange. The
grant remains available for the inverse. The test starts with one probe
and stationary resident words on the route.
"""

from __future__ import annotations

import argparse
from collections.abc import Callable
from fractions import Fraction
from typing import NamedTuple, TypeVar

from pmk_cycle import PERIOD
from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import LINES
from pmk_swap_schedule import service_slots


AXIS = LINES[2]
PORT_PHASE = next(phase for phase, axis in service_slots(1).items() if axis == AXIS)
PROBE = 0
LOADS = ('unloaded', 'loaded', 'saturated')
POLICIES = ('any-free', 'offered-mode')
Word = TypeVar('Word')


class Carrier(NamedTuple):
    site: Direction
    mode: int


class Grant(NamedTuple):
    port_tick: int
    source: Carrier
    destination: Carrier


class Trial(NamedTuple):
    arrival_refresh: int | None
    hops: int
    blocked: int
    final_carrier: Carrier
    grants: tuple[Grant, ...]


def reference_offer(refresh: int, capacity: int, free: int, reference: int) -> bool:
    """Offer whenever the shared, vacancy-weighted phase crosses an integer."""
    phase = (refresh + reference) % capacity
    return (phase + 1) * free // capacity > phase * free // capacity


def simulate_reference(
    loads: tuple[int, ...], refreshes: int, capacity: int, reference: int,
    *, receiver_reference: Callable[[int, int], int] | None = None,
) -> tuple[int, ...]:
    """Return port ticks of probe transfers along a line of bounded pools.

    A pool tracks words and the number of remaining places, without assigning
    a word to a physical carrier label. We exchange the probe for one unit of
    receiver capacity. This models admission timing and pool-level reversal.
    """
    if capacity < 1 or refreshes < 1 or not loads or any(not 0 <= k <= capacity for k in loads):
        raise ValueError('Use positive capacity and time, and an in-range load for every receiver.')

    pools = [{PROBE}] + [
        set(range(1 + i * capacity, 1 + i * capacity + load))
        for i, load in enumerate(loads)
    ]
    initial = [pool.copy() for pool in pools]

    def transfer(source: int, destination: int) -> None:
        if len(pools[destination]) >= capacity:
            raise ValueError('A transfer requires room in its receiving pool.')
        pools[source].remove(PROBE)
        pools[destination].add(PROBE)

    port_ticks = []
    position = 0
    for refresh in range(refreshes):
        free = capacity - len(pools[position + 1])
        phase = reference if receiver_reference is None else receiver_reference(refresh, position + 1)
        if reference_offer(refresh, capacity, free, phase):
            transfer(position, position + 1)
            port_ticks.append(refresh * PERIOD + PORT_PHASE)
            position += 1
            if position == len(loads):
                break

    # Each grant advanced the probe by one along the route. Reverse that
    # many exchanges, returning both the probe and each pool's free capacity.
    for destination in range(position, 0, -1):
        transfer(destination, destination - 1)
    if pools != initial:
        raise ValueError('Reversing the probe exchanges did not restore the pools.')
    return tuple(port_ticks)


def vacancy_swap(
    registers: dict[Carrier, Word | None], source: Carrier, destination: Carrier,
) -> None:
    """Swap exactly one occupied register with a vacancy, in either direction."""
    a, b = registers[source], registers[destination]
    if (a is None) != (b is None):
        registers[source], registers[destination] = b, a


def simulate(
    hops: int, refreshes: int, modes: int, load: str | int, policy: str,
    *, stagger_occupancy: bool = False,
) -> Trial:
    """Offer at most one move per refresh and check the inverse of the run."""
    if min(hops, refreshes) < 1 or modes < 2 or policy not in POLICIES:
        raise ValueError('Choose positive hops and refreshes, at least two modes, and a known policy.')

    # Use a common even period long enough to keep the probe's route distinct.
    side = max(4, 2 * (hops // 2 + 1))
    route = [(0, 0, 0)]
    for _ in range(hops):
        route.append(neighbor(route[-1], AXIS, side))

    if isinstance(load, int) and 0 <= load <= modes:
        occupied = set(range(load))
    elif load == 'unloaded':
        occupied = set()
    elif load == 'loaded':
        occupied = set(range(0, modes, 2))
    elif load == 'saturated':
        occupied = set(range(modes))
    else:
        raise ValueError('Load must be a named preset or an occupied-mode count from zero to capacity.')

    # Staggered receivers keep the same load but shift their occupied mode
    # labels by one at each hop. The port tick and offer order stay fixed.
    registers = {}
    for i, site in enumerate(route):
        shift = max(0, i - 1) if stagger_occupancy else 0
        for mode in range(modes):
            is_occupied = (mode - shift) % modes in occupied
            registers[Carrier(site, mode)] = 1 + i * modes + mode if is_occupied else None
    start_mode = next((mode for mode in range(modes) if mode not in occupied), 0)
    current = Carrier(route[0], start_mode)
    registers[current] = PROBE
    initial = registers.copy()

    grants = []
    blocked = 0
    arrival = None
    position = 0
    for refresh in range(refreshes):
        site = route[position + 1]
        offered = range(modes) if policy == 'any-free' else (refresh % modes,)
        destination = next((Carrier(site, mode) for mode in offered
                            if registers[Carrier(site, mode)] is None), None)
        if destination is None:
            blocked += 1
            continue

        grant = Grant(refresh * PERIOD + PORT_PHASE, current, destination)
        vacancy_swap(registers, grant.source, grant.destination)
        grants.append(grant)
        current = destination
        position += 1
        if position == hops:
            arrival = refresh + 1
            break

    for grant in reversed(grants):
        vacancy_swap(registers, grant.source, grant.destination)
    if registers != initial:
        raise ValueError('reversing the granted swaps did not restore the initial registers')
    return Trial(arrival, position, blocked, current, tuple(grants))


def capacity_sweep(modes: int) -> list[tuple[int, Fraction, Fraction, Fraction]]:
    """Return occupancy and c-normalized speeds for Paper VI and both layouts."""
    # Skip one full offer rotation, then count hops over the next rotation.
    # Keep the route long enough for even an unloaded probe to stay in flight.
    refreshes = 2 * modes
    rows = []
    for occupied in range(modes + 1):
        speeds = []
        for stagger in (False, True):
            trial = simulate(refreshes + 1, refreshes, modes, occupied, 'offered-mode',
                             stagger_occupancy=stagger)
            measured_hops = sum(grant.port_tick >= modes * PERIOD for grant in trial.grants)
            speeds.append(Fraction(measured_hops, modes))
        # Paper VI, Eq. (15), with occupancy as the proxy for local information load.
        paper_speed = Fraction(modes - occupied, modes)
        rows.append((occupied, paper_speed, speeds[0], speeds[1]))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--hops', type=int, default=6)
    parser.add_argument('--refreshes', type=int, default=16)
    parser.add_argument('--modes', type=int, default=16)
    output = parser.add_mutually_exclusive_group()
    output.add_argument('--sweep', action='store_true', help='Compare every occupancy with Paper VI.')
    output.add_argument('--reference-sweep', action='store_true', help='Sweep shared-reference admission.')
    parser.add_argument('--reference-phase', type=int, default=0, help='Shared phase at the first refresh.')
    args = parser.parse_args()
    if min(args.hops, args.refreshes) < 1 or args.modes < 2:
        parser.error('Choose positive hops and refreshes and at least two modes.')

    if args.reference_sweep:
        capacity = args.modes
        print(f'Shared phase {args.reference_phase % capacity}, {capacity} modes per site, '
              f'port phase {PORT_PHASE} of the {PERIOD}-tick refresh')
        print(f'{"Occupied":>8} {"Paper VI":>10} {"Measured":>10}  Admission over one rotation')
        for load in range(capacity + 1):
            ticks = simulate_reference((load,) * (capacity + 1), capacity, capacity, args.reference_phase)
            used = {tick // PERIOD for tick in ticks}
            pattern = ''.join('+' if refresh in used else '.' for refresh in range(capacity))
            expected = Fraction(capacity - load, capacity)
            measured = Fraction(len(used), capacity)
            print(f'{load:>8} {str(expected):>10} {str(measured):>10}  {pattern}')
        return

    if args.sweep:
        print(f'Speed / c on the {PERIOD}-tick refresh, with {args.modes} modes per site')
        print(f'{"Occupied":>8} {"Paper VI":>10} {"Aligned":>10} {"Staggered":>10}')
        for occupied, paper, aligned, staggered in capacity_sweep(args.modes):
            print(f'{occupied:>8} {str(paper):>10} {str(aligned):>10} {str(staggered):>10}')
        return

    print(f'{args.hops} hops offered over {args.refreshes} refreshes, '
          f'{args.modes} modes per site, port phase {PORT_PHASE}')
    print(f'{"Policy":<14} {"Load":<11} {"Arrival refresh":>15} {"Hops":>6} {"Blocked":>8}')
    for policy in POLICIES:
        for load in LOADS:
            result = simulate(args.hops, args.refreshes, args.modes, load, policy)
            arrival = str(result.arrival_refresh) if result.arrival_refresh is not None else 'still waiting'
            print(f'{policy:<14} {load:<11} {arrival:>15} {result.hops:>6} {result.blocked:>8}')
    print('Every run reversed to its initial registers using the retained grants.')


if __name__ == '__main__':
    main()
