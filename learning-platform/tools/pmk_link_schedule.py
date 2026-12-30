"""Schedule matched reads and writes on the 12 spatial lattice ports.

Each site uses the common refresh phase and its local coordinate parity.
For any one link direction, parity labels alternate along the parallel
lines of links. This gives two disjoint matchings, each served both ways.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from itertools import product
from typing import NamedTuple

from pmk_cycle import IDLE_PHASES, PERIOD


Direction = tuple[int, int, int]
LINES = ((1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1))


def opposite(direction: Direction) -> Direction:
    x, y, z = direction
    return -x, -y, -z


PORTS = frozenset(LINES + tuple(map(opposite, LINES)))


class Matching(NamedTuple):
    direction: Direction
    axis: int
    parity: int
    reversed_flow: bool


class Operation(NamedTuple):
    kind: str
    port: Direction | None = None


MATCHINGS = tuple(
    Matching(direction, next(i for i, step in enumerate(direction) if step), parity, reverse)
    for direction in LINES
    for parity in (0, 1)
    for reverse in (False, True)
)
SERVICE_PHASES = tuple(phase for phase in range(PERIOD) if phase not in IDLE_PHASES)
PORT_PHASES = SERVICE_PHASES[:len(MATCHINGS)]
PLAN = dict(zip(PORT_PHASES, MATCHINGS, strict=True))
# The first four port phases give every node two reads and two writes.
REFERENCE_PHASE = min(phase for phase in IDLE_PHASES if phase > PORT_PHASES[3])


def node_operation(site: Direction, phase: int) -> Operation:
    """Return the single operation of this site at the given phase."""
    phase %= PERIOD
    matching = PLAN.get(phase)
    if matching is None:
        if phase == REFERENCE_PHASE:
            return Operation('compare')
        return Operation('idle' if phase in IDLE_PHASES else 'unassigned')

    base_end = site[matching.axis] % 2 == matching.parity
    port = matching.direction if base_end else opposite(matching.direction)
    kind = 'write' if base_end != matching.reversed_flow else 'read'
    return Operation(kind, port)


def verify(side: int) -> tuple[int, int]:
    """Check all endpoints on an even periodic spatial lattice."""
    # Use the equal-axis periodic quotient in pmk_duplex_schedule.neighbor.
    # The chosen parity flips on every hop along a direction's ring.
    # An odd-length ring would return to its starting site with the opposite
    # label, so its sender and receiver roles could not alternate consistently.
    if side < 4 or side % 2:
        raise ValueError('the periodic side length must be even and at least 4')

    sites = tuple(site for site in product(range(side), repeat=3) if sum(site) % 2 == 0)
    expected_ports = Counter((kind, port) for kind in ('read', 'write') for port in PORTS)
    transfers = 0
    for site in sites:
        schedule = tuple(node_operation(site, phase) for phase in range(PERIOD))
        port_operations = Counter(op for op in schedule if op.port is not None)
        if port_operations != expected_ports:
            raise ValueError(f'incomplete port coverage at {site}')
        for phase, (kind, port) in enumerate(schedule):
            if port is None:
                continue
            neighbor = tuple((x + step) % side for x, step in zip(site, port, strict=True))
            expected = Operation('read' if kind == 'write' else 'write', opposite(port))
            if node_operation(neighbor, phase) != expected:
                raise ValueError(f'unmatched {kind} at {site} on phase {phase}')
            transfers += kind == 'write'
    return len(sites), transfers


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site', type=int, nargs=3, default=(0, 0, 0), metavar=('X', 'Y', 'Z'))
    parser.add_argument('--verify-side', type=int, default=4, help='even periodic side length for checks')
    args = parser.parse_args()
    site = tuple(args.site)
    if sum(site) % 2:
        parser.error('Choose a spatial site with even X+Y+Z.')
    try:
        sites, transfers = verify(args.verify_side)
    except ValueError as error:
        parser.error(str(error))
    print(f'Verified {transfers} matched link transfers across {sites} sites.', file=sys.stderr)
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(('phase', 'operation', 'port_x', 'port_y', 'port_z'))
    for phase in range(PERIOD):
        kind, port = node_operation(site, phase)
        writer.writerow((phase, kind, *(port or ('', '', ''))))


if __name__ == '__main__':
    main()
