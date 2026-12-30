"""Test reuse of the same two port registers across the six axis ticks.

The test keeps all uncombined arrivals in local storage and checks whether
that storage can fit into a smaller number of independently usable modes.
"""

from __future__ import annotations

import argparse
from itertools import product

import numpy as np

from pmk_carrier_node import (
    COIN, ENCODE, PORT_DIRECTIONS, PORT_MODES, Node, axis_arrivals, couple, refresh, undo_refresh,
)
from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import LINES


def collect_with_bank(prepared: dict[Direction, Node], site: Direction, side: int) -> np.ndarray:
    """Reuse an eight-mode transfer bank and retain the completed arrivals."""
    bank = np.empty((2, PORT_MODES), dtype=complex)
    retained = np.empty_like(prepared[site].ports)
    for axis in range(len(LINES)):
        bank[:] = axis_arrivals(prepared, site, axis, side)
        retained[2 * axis:2 * axis + 2] = bank
    return retained


def refresh_with_bank(nodes: dict[Direction, Node], side: int) -> dict[Direction, Node]:
    """Run the existing refresh with one reusable transfer bank per site."""
    prepared = {site: couple(node) for site, node in nodes.items()}
    updated = {}
    for site, node in prepared.items():
        gathered = couple(Node(node.core, collect_with_bank(prepared, site, side)))
        updated[site] = Node(COIN @ gathered.core, gathered.ports)
    return updated


def check_reuse(side: int) -> tuple[np.ndarray, np.ndarray]:
    """Check reversibility, then measure the rank of arrivals at one site."""
    sites = tuple(site for site in product(range(side), repeat=3) if sum(site) % 2 == 0)
    port_shape = (len(PORT_DIRECTIONS), PORT_MODES)
    core_modes = ENCODE.shape[1]
    rng = np.random.default_rng(43)
    nodes = {
        site: Node(rng.normal(size=core_modes) + 1j * rng.normal(size=core_modes),
                   rng.normal(size=port_shape) + 1j * rng.normal(size=port_shape))
        for site in sites
    }
    reused = refresh_with_bank(nodes, side)
    undone = undo_refresh(reused, side)
    for site, expected in refresh(nodes, side).items():
        np.testing.assert_allclose(reused[site].core, expected.core, atol=3e-14, rtol=0)
        np.testing.assert_allclose(reused[site].ports, expected.ports, atol=3e-14, rtol=0)
        np.testing.assert_allclose(undone[site].core, nodes[site].core, atol=3e-14, rtol=0)
        np.testing.assert_allclose(undone[site].ports, nodes[site].ports, atol=3e-14, rtol=0)

    origin = (0, 0, 0)
    empty = Node(np.zeros(core_modes, complex), np.zeros(port_shape, complex))
    field = dict.fromkeys(sites, empty)
    arrivals = []
    outputs = []
    for direction in PORT_DIRECTIONS:
        source = neighbor(origin, direction, side)
        for basis in np.eye(core_modes, dtype=complex):
            prepared = field | {source: couple(Node(basis, empty.ports))}
            received = collect_with_bank(prepared, origin, side)
            gathered = couple(Node(empty.core, received))
            arrivals.append(received.ravel())
            outputs.append(np.concatenate((COIN @ gathered.core, gathered.ports.ravel())))
    return np.column_stack(arrivals), np.column_stack(outputs)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--side', type=int, default=4, help='even periodic side length')
    parser.add_argument('--capacity', type=int, default=32, help='trial capacity in independent modes')
    args = parser.parse_args()
    if args.side < 4 or args.side % 2 or args.capacity < 1:
        parser.error('Use an even side length of at least 4 and a positive capacity.')
    arrivals, outputs = check_reuse(args.side)
    ranks = [int(np.linalg.matrix_rank(arrivals[:2 * PORT_MODES * k])) for k in range(1, len(LINES) + 1)]
    singular_values = np.linalg.svd(outputs, compute_uv=False)
    output_rank = np.linalg.matrix_rank(outputs)
    print(f'Reused one {2 * PORT_MODES}-mode transfer bank. The full refresh still reverses.')
    print(f'Independent arrivals after each successive axis {ranks}')
    print(f'Independent local output modes reached from clean ports {output_rank}')
    if args.capacity < output_rank:
        print(f'Capacity {args.capacity} leaves at least {output_rank - args.capacity} directions '
              f'that need storage elsewhere.')
        print(f'Best rank-{args.capacity} linear approximation loses at least '
              f'{singular_values[args.capacity]:.6f} in operator norm.')
    else:
        print(f'Capacity {args.capacity} meets this clean-port rank lower bound.')


if __name__ == '__main__':
    main()
