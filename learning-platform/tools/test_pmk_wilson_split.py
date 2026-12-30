from unittest import TestCase

import numpy as np

from pmk_bound_clock import ALPHA, BETA, WALL_HOP
from pmk_wilson_split import apply_original_wilson_split_periodic, apply_wilson_split_periodic


class WilsonSplitTests(TestCase):
    def test_corrected_split_fixes_all_four_uniform_vacuum_modes(self) -> None:
        # Paper II Eq. 18: positive chirality on wall 1, negative on wall 2.
        basis = np.eye(8, dtype=complex)[:, (0, 1, 6, 7)]
        np.testing.assert_array_equal(WALL_HOP @ basis, np.zeros_like(basis))
        tau = 0.1
        for mode in basis.T:
            field = np.broadcast_to(mode, (3, 2, 4, 8))
            original = apply_original_wilson_split_periodic(field, tau)
            corrected = apply_wilson_split_periodic(field, tau)
            np.testing.assert_allclose(corrected, field, atol=1e-14, rtol=0)
            self.assertGreater(np.linalg.norm(original[0, 0, 0] - mode), 0.01)

    def test_original_uniform_symbol_reproduces_paper_phase_gap(self) -> None:
        columns = [apply_original_wilson_split_periodic(mode.reshape(1, 1, 1, 8), 0.1).ravel()
                   for mode in np.eye(8)]
        symbol = np.column_stack(columns)
        phases = np.angle(np.linalg.eigvals(symbol))
        self.assertAlmostEqual(np.min(np.abs(phases)), 7.47e-4, delta=1e-6)
        np.testing.assert_allclose(symbol.conj().T @ symbol, np.eye(8), atol=1e-14, rtol=0)

    def test_original_matches_eq_22_on_a_nonzero_momentum_mode(self) -> None:
        shape = (3, 4, 5)
        momentum = 2 * np.pi / np.array(shape)
        wave = np.exp(1j * np.einsum('i,i...->...', momentum, np.indices(shape)))[..., None]
        spinor = np.arange(1, 9) + 1j * np.arange(8)
        tau = 0.23
        identity = np.eye(8)
        axes = [np.cos(tau) * identity + 1j * np.sin(tau) * (np.cos(k) * BETA - np.sin(k) * alpha)
                for k, alpha in zip(momentum, ALPHA, strict=True)]
        energies, vectors = np.linalg.eigh(WALL_HOP + 3 * BETA)
        onsite = (vectors * np.exp(-1j * tau * energies)) @ vectors.conj().T
        expected = wave * (onsite @ axes[0] @ axes[1] @ axes[2] @ spinor)
        np.testing.assert_allclose(apply_original_wilson_split_periodic(wave * spinor, tau),
                                   expected, atol=3e-14, rtol=1e-14)

    def test_both_splits_preserve_norm_for_an_inhomogeneous_field(self) -> None:
        rng = np.random.default_rng(43)
        shape = (4, 3, 5, 8)
        field = rng.normal(size=shape) + 1j * rng.normal(size=shape)
        for apply in (apply_original_wilson_split_periodic, apply_wilson_split_periodic):
            self.assertAlmostEqual(np.linalg.norm(apply(field, 0.23)), np.linalg.norm(field), places=12)
