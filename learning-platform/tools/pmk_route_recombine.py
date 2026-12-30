"""Test reversible combiners for the two full-walk route amplitudes.

The inputs are the two eight-mode arrivals from pmk_route_phase. For a
coherent pair from one source, their joint state lies in the image of the
stacked route operators. CarrierCombiner assembles the two port basis
changes and the independently controlled mode rotations for a fixed node.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import permutations
from math import sqrt

import numpy as np

from pmk_route_phase import route_operators


@dataclass(frozen=True)
class CarrierCombiner:
    """Two fixed port basis changes followed by one rotation per mode pair."""

    basis_a: np.ndarray
    basis_b: np.ndarray
    cosines: np.ndarray
    sines: np.ndarray

    @classmethod
    def calibrate(cls, route_a: np.ndarray, route_b: np.ndarray) -> CarrierCombiner:
        """Choose port bases and rotation coefficients for the route operators."""
        # A thin orthonormal basis spans the possible pairs of arrivals,
        # even if one route operator is singular. In these port bases the
        # columns of its two halves are c_i and s_i times matching vectors.
        joint = np.vstack((route_a, route_b))
        subspace, _, _ = np.linalg.svd(joint, full_matrices=False)
        port_a, port_b = np.split(subspace, 2)
        left_a, c, source_adjoint = np.linalg.svd(port_a)
        aligned_b = port_b @ source_adjoint.conj().T
        left_b, _, right_b = np.linalg.svd(aligned_b)
        basis_b = right_b.conj().T @ left_b.conj().T
        s = np.linalg.norm(aligned_b, axis=0)
        norm = np.hypot(c, s)
        return cls(left_a.conj().T, basis_b, c / norm, s / norm)

    def _rotate(
        self, port_a: np.ndarray, port_b: np.ndarray, *, inverse: bool = False
    ) -> tuple[np.ndarray, np.ndarray]:
        # Columns, when present, are separate input states.
        shape = (len(self.cosines),) + (1,) * (port_a.ndim - 1)
        c = self.cosines.reshape(shape)
        s = self.sines.reshape(shape)
        if inverse:
            s = -s
        return c * port_a + s * port_b, -s * port_a + c * port_b

    def apply(self, port_a: np.ndarray, port_b: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Apply the node operation to the current port amplitudes."""
        return self._rotate(self.basis_a @ port_a, self.basis_b @ port_b)

    def undo(self, first: np.ndarray, second: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Recover both arrivals from both outputs."""
        port_a, port_b = self._rotate(first, second, inverse=True)
        return self.basis_a.conj().T @ port_a, self.basis_b.conj().T @ port_b


def combiner(route_a: np.ndarray, route_b: np.ndarray) -> np.ndarray:
    """Rotate the joint arrival subspace onto the first eight output modes."""
    joint = np.vstack((route_a, route_b))
    basis, _, source_basis = np.linalg.svd(joint, full_matrices=True)
    gate = basis.conj().T
    # Choose the first port's basis so its map from the source is the
    # positive square root of A†A+B†B.
    gate[:route_a.shape[1]] = source_basis.conj().T @ gate[:route_a.shape[1]]
    return gate


def power_fraction(part: np.ndarray, whole: np.ndarray) -> float:
    return float((np.linalg.norm(part) / np.linalg.norm(whole))**2)


def check_carrier_pulses(route_a: np.ndarray, route_b: np.ndarray) -> None:
    """Measure what branch pulses can do in the proposed two-port encoding."""
    # The smallest singular value gives the least residual in the second
    # port over all 2x2 branch mixers, including exchange and phase pulses.
    ports = np.stack((route_a.ravel(), route_b.ravel()))
    branch_values = np.linalg.svd(ports, compute_uv=False)
    class_blind = branch_values[-1]**2 / np.sum(branch_values**2)
    paired = np.stack((route_a, route_b), axis=1)
    pair_values = np.linalg.svd(paired, compute_uv=False)
    same_index = np.sum(pair_values[:, -1]**2) / np.sum(pair_values**2)
    print(f"Best common branch mixer: {class_blind:.6%} power remains in the second port")
    print(f"Best independent same-index mixers: {same_index:.6%} remains")

    modes = route_a.shape[0]
    alternatives = np.stack((np.broadcast_to(route_a[:, None, :], (modes, modes, modes)),
                             np.broadcast_to(route_b[None, :, :], (modes, modes, modes))), axis=2)
    losses = np.linalg.svd(alternatives, compute_uv=False)[..., -1]**2
    relabeled = min(losses[np.arange(modes), pairing].sum()
                    for pairing in permutations(range(modes))) / np.sum(pair_values**2)
    print(f"Best independent mixers after port relabeling: {relabeled:.6%} remains")


def check_reunions(route_a: np.ndarray, route_b: np.ndarray, reunions: int) -> None:
    node = CarrierCombiner.calibrate(route_a, route_b)
    state = np.eye(route_a.shape[1], dtype=complex)
    max_spill = max_inverse_error = 0.0
    for _ in range(reunions):
        arrivals = route_a @ state, route_b @ state
        first, second = node.apply(*arrivals)
        recovered = node.undo(first, second)
        scale = np.linalg.norm(arrivals)
        max_spill = max(max_spill, np.linalg.norm(second) / scale)
        max_inverse_error = max(max_inverse_error,
                                np.linalg.norm(np.array(recovered) - arrivals) / scale)
        np.testing.assert_allclose(np.linalg.norm((first, second)), scale, rtol=3e-14, atol=0)
        state = first / np.linalg.norm(first)
    assert max_spill < 3e-11 and max_inverse_error < 3e-14
    angles = np.degrees(np.arctan2(node.sines, node.cosines))
    print("Angles after the port basis changes (degrees)", angles.round(3))
    print(f"Same node gate at {reunions} reunions")
    print(f"  Largest second-port relative amplitude {max_spill:.3e}")
    print(f"  Largest inverse relative amplitude error {max_inverse_error:.3e}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tau", type=float, default=0.1)
    parser.add_argument("--samples", type=int, default=26)
    parser.add_argument("--reunions", type=int, default=5)
    args = parser.parse_args()
    if not 0 < args.tau <= 1 or args.samples < 26 or args.reunions < 1:
        parser.error("Use tau in (0, 1], at least 26 spatial samples, and a positive reunion count.")

    route_a, route_b = route_operators(args.tau, 1 + sqrt(2) - 0.2, args.samples)
    joint = np.vstack((route_a, route_b))
    gate = combiner(route_a, route_b)
    inverse = gate.conj().T
    first, second = np.split(gate @ joint, 2)
    scale = np.linalg.norm(joint, ord=2)
    residual = np.linalg.norm(second, ord=2) / scale
    inverse_error = np.linalg.norm(inverse @ np.vstack((first, second)) - joint, ord=2) / scale
    np.testing.assert_allclose(gate @ inverse, np.eye(len(gate)), atol=3e-14, rtol=0)
    np.testing.assert_allclose(first.conj().T @ first, joint.conj().T @ joint, atol=3e-14 * scale**2, rtol=0)
    assert residual < 3e-14 and inverse_error < 3e-14

    # The balanced add/subtract gate has a different first-port map.
    # Its difference output records the amplitude excluded from the sum.
    balanced_difference = (route_a - route_b) / sqrt(2)
    print(f"Joint input dimension: {len(gate)}; coherent source rank: {np.linalg.matrix_rank(joint)}")
    print(f"Fixed combiner: second-port relative amplitude residual {residual:.3e}")
    print(f"Fixed combiner: inverse relative amplitude error {inverse_error:.3e}")
    print(f"Balanced add/subtract: second-port power for source mode 0: "
          f"{power_fraction(balanced_difference[:, 0], joint[:, 0]):.6%}")
    print(f"Balanced add/subtract: second-port power across all source basis modes: "
          f"{power_fraction(balanced_difference, joint):.6%}")
    print(f"Independent-arrival example, port A alone, mode 0: "
          f"{power_fraction(gate[8:, 0], gate[:, 0]):.6%} on second port")
    check_carrier_pulses(route_a, route_b)
    check_reunions(route_a, route_b, args.reunions)


if __name__ == "__main__":
    main()
