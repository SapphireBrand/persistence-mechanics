"""Match the aligned link operators to 12 ports in a reversible prototype.

Use the walk's forward and backward spinor doublets as the reference
encoding, then rotate that frame onto each of the six spatial axes.
Each port has one doublet per wall. Keep all port modes through the
refresh so arbitrary incoming amplitudes survive the local update.
"""

from __future__ import annotations

import argparse
from itertools import product
from math import sqrt
from typing import NamedTuple

import numpy as np

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS
from pmk_bound_clock import ALPHA_SPIN, BETA_SPIN, I2, X, Y, Z, onsite_coin
from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import LINES, opposite


PORT_DIRECTIONS = tuple(direction for axis in LINES for direction in (axis, opposite(axis)))
# The same native labels are represented separately for each wall and port.
PORT_CARRIERS = {
    direction: tuple((wall, carrier) for wall in range(2) for carrier in carriers)
    for axis in LINES
    for direction, carriers in ((axis, LIVE_CARRIERS), (opposite(axis), RECORD_CARRIERS))
}
PORT_MODES = len(PORT_CARRIERS[LINES[0]])
COIN = onsite_coin(0.1, 1 + sqrt(2) - 0.2)
BACKWARD = np.vstack((I2, -1j * Z)) / sqrt(2)
FORWARD = np.vstack((I2, 1j * Z)) / sqrt(2)


class AxisMatch(NamedTuple):
    positive: np.ndarray
    negative: np.ndarray
    link: np.ndarray
    transfer: np.ndarray


def match_axis(axis: Direction) -> AxisMatch:
    """Match the two port doublets to the root operator on both walls."""
    nx, ny, nz = np.array(axis) / np.linalg.norm(axis)
    pauli = nx * X + ny * Y + nz * Z
    spin_rotation = (I2 + pauli @ Z) / sqrt(2 * (1 + nz))
    rotation = np.kron(I2, spin_rotation)
    positive = np.kron(I2, rotation @ BACKWARD)
    negative = np.kron(I2, rotation @ FORWARD)

    directional_alpha = sum(c * matrix for c, matrix in zip((nx, ny, nz), ALPHA_SPIN, strict=True))
    link = np.kron(I2, (BETA_SPIN + 1j * directional_alpha) / 2)
    # rootHop uses the adjoint of the link coefficient from x to x + axis.
    transfer = negative.conj().T @ link.conj().T @ positive
    return AxisMatch(positive, negative, link, transfer)


MATCHES = tuple(match_axis(axis) for axis in LINES)
PORT_BASES = tuple(basis for match in MATCHES for basis in (match.positive, match.negative))
ENCODE = np.vstack([basis.conj().T for basis in PORT_BASES]) / sqrt(len(LINES))


class Node(NamedTuple):
    core: np.ndarray
    ports: np.ndarray


def couple(node: Node) -> Node:
    """Exchange the core with the eight-dimensional image of ENCODE."""
    ports = node.ports.reshape(-1)
    gathered = ENCODE.conj().T @ ports
    # The orthogonal part of the arrivals remains in the port registers.
    outgoing = ports + ENCODE @ (node.core - gathered)
    return Node(gathered, outgoing.reshape(node.ports.shape))


def axis_arrivals(
    prepared: dict[Direction, Node], site: Direction, axis_index: int, side: int,
) -> tuple[np.ndarray, np.ndarray]:
    """Read the two four-mode arrivals of one axis from the frozen outputs."""
    axis = LINES[axis_index]
    match = MATCHES[axis_index]
    ahead = prepared[neighbor(site, axis, side)].ports
    behind = prepared[neighbor(site, opposite(axis), side)].ports
    first = 2 * axis_index
    return (match.transfer.conj().T @ ahead[first + 1],
            match.transfer @ behind[first])


def exchange(nodes: dict[Direction, Node], side: int) -> dict[Direction, Node]:
    """Prepare the ports, exchange along all six axes, then gather arrivals."""
    prepared = {site: couple(node) for site, node in nodes.items()}
    result = {}
    for site, node in prepared.items():
        arrivals = np.empty_like(node.ports)
        for i in range(len(LINES)):
            arrivals[2 * i:2 * i + 2] = axis_arrivals(prepared, site, i, side)
        result[site] = couple(Node(node.core, arrivals))
    return result


def refresh(nodes: dict[Direction, Node], side: int) -> dict[Direction, Node]:
    """Exchange previously published values, then update the local cores."""
    return {site: Node(COIN @ node.core, node.ports) for site, node in exchange(nodes, side).items()}


def undo_refresh(nodes: dict[Direction, Node], side: int) -> dict[Direction, Node]:
    """Undo the on-site operation, then reverse the exchanges."""
    restored_cores = {site: Node(COIN.conj().T @ node.core, node.ports)
                      for site, node in nodes.items()}
    return exchange(restored_cores, side)


def verify(side: int) -> int:
    tolerance = 3e-14
    for match in MATCHES:
        np.testing.assert_allclose(match.negative @ match.transfer @ match.positive.conj().T,
                                   match.link.conj().T, atol=tolerance, rtol=0)
        np.testing.assert_allclose(match.transfer.conj().T @ match.transfer, np.eye(PORT_MODES),
                                   atol=tolerance, rtol=0)
        np.testing.assert_allclose(match.positive @ match.positive.conj().T,
                                   match.link @ match.link.conj().T, atol=tolerance, rtol=0)
        np.testing.assert_allclose(match.negative @ match.negative.conj().T,
                                   match.link.conj().T @ match.link, atol=tolerance, rtol=0)
    np.testing.assert_allclose(ENCODE.conj().T @ ENCODE, np.eye(8), atol=tolerance, rtol=0)

    sites = tuple(site for site in product(range(side), repeat=3) if sum(site) % 2 == 0)
    rng = np.random.default_rng(43)
    shape = (len(PORT_DIRECTIONS), PORT_MODES)
    nodes = {
        site: Node(rng.normal(size=8) + 1j * rng.normal(size=8),
                   rng.normal(size=shape) + 1j * rng.normal(size=shape))
        for site in sites
    }
    evolved = refresh(nodes, side)
    restored = undo_refresh(evolved, side)
    for site, node in nodes.items():
        np.testing.assert_allclose(restored[site].core, node.core, atol=tolerance, rtol=0)
        np.testing.assert_allclose(restored[site].ports, node.ports, atol=tolerance, rtol=0)
    input_weight = sum(np.linalg.norm(n.core)**2 + np.linalg.norm(n.ports)**2 for n in nodes.values())
    output_weight = sum(np.linalg.norm(n.core)**2 + np.linalg.norm(n.ports)**2 for n in evolved.values())
    np.testing.assert_allclose(output_weight, input_weight, atol=0, rtol=tolerance)

    origin = (0, 0, 0)
    seed = nodes[origin].core
    pulse = {site: Node(seed if site == origin else np.zeros_like(seed), np.zeros(shape, complex))
             for site in sites}
    expected = {}
    for axis, match in zip(LINES, MATCHES, strict=True):
        expected[neighbor(origin, axis, side)] = COIN @ match.link.conj().T @ seed / len(LINES)
        expected[neighbor(origin, opposite(axis), side)] = COIN @ match.link @ seed / len(LINES)
    for site, node in refresh(pulse, side).items():
        np.testing.assert_allclose(node.core, expected.get(site, 0), atol=tolerance, rtol=0)
        if site not in expected:
            np.testing.assert_allclose(node.ports, 0, atol=tolerance, rtol=0)
    return len(sites)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-side', type=int, default=4)
    args = parser.parse_args()
    if args.verify_side < 4 or args.verify_side % 2:
        parser.error('Choose an even periodic side length of at least 4.')
    sites = verify(args.verify_side)
    print(f'Matched {len(PORT_DIRECTIONS)} ports with {PORT_MODES} modes per port.')
    print(f'Verified a reversible refresh across {sites} sites with 8 core and 48 port modes per site.')
    print('A one-refresh pulse reached only the 12 neighbors.')


if __name__ == '__main__':
    main()
