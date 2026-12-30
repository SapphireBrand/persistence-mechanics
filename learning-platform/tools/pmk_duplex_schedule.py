"""Schedule simultaneous reads and writes on 12 ports per refresh.

All nodes share a direction cursor. A node publishes toward that direction
and reads from the opposite direction. Writes are captured before the
transfer so arrivals can affect subsequent writes. The remaining 31 ticks
are available for internal work. Continuous port service is also available.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from itertools import product
from math import lcm
from typing import NamedTuple, TypeVar

from pmk_cycle import PERIOD
from pmk_link_schedule import Direction, LINES, opposite


DIRECTIONS = LINES + tuple(map(opposite, LINES))
DIRECTION_PERIOD = len(DIRECTIONS)
JOINT_PERIOD = lcm(PERIOD, DIRECTION_PERIOD)
SERVICE_PHASES = tuple(PERIOD * i // DIRECTION_PERIOD for i in range(DIRECTION_PERIOD))
PORT_AT_PHASE = dict(zip(SERVICE_PHASES, DIRECTIONS, strict=True))
REFERENCE_PHASE = SERVICE_PHASES[1] + 1
Word = TypeVar('Word')


class PortPair(NamedTuple):
    read_from: Direction
    write_to: Direction


def port_pair(tick: int) -> PortPair:
    """Return the ports shared by all nodes on this tick."""
    write_to = DIRECTIONS[tick % DIRECTION_PERIOD]
    return PortPair(opposite(write_to), write_to)


def refresh_port_pair(tick: int) -> PortPair | None:
    """Serve each port once per refresh, with service gaps of three or four ticks."""
    write_to = PORT_AT_PHASE.get(tick % PERIOD)
    return PortPair(opposite(write_to), write_to) if write_to is not None else None


# The periodic model requires the spatial lattice rotations to preserve its
# wraparound identifications. If L is the first return along direction d, a
# rotation g gives a return after L steps along g(d). Applying the inverse
# rotation shows g(d) cannot have an earlier first return. The six undirected
# link directions are related by these rotations, so their periods agree.
# In the orthogonal-coordinate quotient used here, rotations that exchange
# axes require the same modulus on x, y, and z. The single side parameter
# implements that choice of quotient. The argument gives equality of periods
# and leaves their numerical value as an input to the model.
def neighbor(site: Direction, direction: Direction, side: int | None) -> Direction:
    x, y, z = site
    dx, dy, dz = direction
    if side is None:
        return x + dx, y + dy, z + dz
    return (x + dx) % side, (y + dy) % side, (z + dz) % side


def transfer(
    published: dict[Direction, Word], tick: int, side: int | None, *, continuous: bool = True
) -> dict[Direction, Word]:
    """Deliver the words published for this tick, if it is a port tick."""
    pair = port_pair(tick) if continuous else refresh_port_pair(tick)
    if pair is None:
        return {}
    return {neighbor(site, pair.write_to, side): word for site, word in published.items()}


def verify(side: int, *, continuous: bool = True) -> tuple[int, int]:
    """Check endpoint agreement, port coverage, and the joint repeat period."""
    if side < 4 or side % 2:
        raise ValueError('the periodic side length must be even and at least 4')
    sites = tuple(site for site in product(range(side), repeat=3) if sum(site) % 2 == 0)
    initial = {site: index for index, site in enumerate(sites)}
    words = initial
    writes: Counter[Direction] = Counter()
    reads: Counter[Direction] = Counter()
    cycle = JOINT_PERIOD if continuous else PERIOD
    for tick in range(cycle):
        pair = port_pair(tick) if continuous else refresh_port_pair(tick)
        incoming = transfer(words, tick, side, continuous=continuous)
        if pair is None:
            if incoming:
                raise ValueError(f'unexpected arrivals on internal tick {tick}')
            continue
        expected = {site: words[neighbor(site, pair.read_from, side)] for site in sites}
        if incoming != expected:
            raise ValueError(f'reads and writes disagree at tick {tick}')
        reads[pair.read_from] += 1
        writes[pair.write_to] += 1
        words = incoming

    visits = JOINT_PERIOD // DIRECTION_PERIOD if continuous else 1
    expected_counts = Counter({direction: visits for direction in DIRECTIONS})
    if reads != expected_counts or writes != expected_counts or words != initial:
        raise ValueError('the coordinated schedule failed to close')
    return len(sites), sum(writes.values()) * len(sites)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refreshes', type=int, default=1, help='number of 43-tick refreshes to print')
    parser.add_argument('--verify-side', type=int, default=4, help='even periodic side length for checks')
    parser.add_argument('--continuous', action='store_true', help='serve one port pair on every tick')
    args = parser.parse_args()
    if args.refreshes < 1:
        parser.error('The refresh count must be positive.')
    try:
        sites, transfers = verify(args.verify_side, continuous=args.continuous)
    except ValueError as error:
        parser.error(str(error))
    cycle = JOINT_PERIOD if args.continuous else PERIOD
    print(f'Verified {transfers} matched transfers across {sites} sites and {cycle} ticks.',
          file=sys.stderr)
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(('tick', 'phase', 'read_x', 'read_y', 'read_z', 'write_x', 'write_y', 'write_z',
                     'operation'))
    for tick in range(args.refreshes * PERIOD):
        phase = tick % PERIOD
        pair = port_pair(tick) if args.continuous else refresh_port_pair(tick)
        if pair is None:
            operation = 'compare' if phase == REFERENCE_PHASE else 'internal'
            writer.writerow((tick, phase, '', '', '', '', '', '', operation))
        else:
            writer.writerow((tick, phase, *pair.read_from, *pair.write_to, 'transfer'))


if __name__ == '__main__':
    main()
