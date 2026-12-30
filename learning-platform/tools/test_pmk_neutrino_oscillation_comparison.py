"""Compare Paper IV and Lean mixing with the same relativistic propagation."""

from math import acos, degrees, pi, sqrt
from unittest import TestCase

import numpy as np
from numpy.typing import ArrayLike

from pmk_flavor_crossing import PAPER_VACUUM_IMPEDANCE, three_flavor_matrix, three_flavor_program
from pmk_pmns import pmns_matrix


HBAR_C_EV_M = 1.973269804e-7


def lean_pmns_parameters() -> tuple[float, float, float, float]:
    """Return squared sines in 12, 23, 13 order and the phase in radians."""
    # ParticleTransfer/PMNS.lean at 4cf1545ddce2d62a444ab9dc919941f50587b0b9.
    # Use the common impedance, within Lean's geometricIndex bounds.
    sin2_12 = pi / 10
    sin2_23 = (1 + pi / 21) / 2
    sin2_13 = 3 / PAPER_VACUUM_IMPEDANCE
    cosine = ((sin2_12 - (1 - sin2_12) * sin2_13) * (2 * sin2_23 - 1)
              / (4 * sqrt((1 - sin2_12) * sin2_12 * (1 - sin2_23) * sin2_23 * sin2_13)))
    return sin2_12, sin2_23, sin2_13, 2 * pi - acos(cosine)


def lean_pmns_matrix() -> np.ndarray:
    sin2_12, sin2_23, sin2_13, phase = lean_pmns_parameters()
    return three_flavor_matrix(three_flavor_program(sqrt(sin2_12), sqrt(sin2_13), sqrt(sin2_23), phase))


def vacuum_oscillate(
    flavor_amplitudes: ArrayLike, mass_squared_ev2: ArrayLike, *, distance_km: float, energy_gev: float,
    mixing: np.ndarray, antineutrino: bool = False,
) -> np.ndarray:
    if antineutrino:
        mixing = mixing.conj()
    masses = np.asarray(mass_squared_ev2, dtype=float)
    # Standard phase m²L/(2Eℏc), with km/GeV converted to m/eV.
    phase = (masses - masses[0]) * distance_km / energy_gev * (1e-6 / (2 * HBAR_C_EV_M))
    mass_amplitudes = mixing.conj().T @ flavor_amplitudes
    return mixing @ (np.exp(-1j * phase) * mass_amplitudes)


class NeutrinoOscillationComparisonTests(TestCase):
    def test_lean_matrix_obeys_the_equal_modulus_rule_and_cp_interval(self) -> None:
        mixing = lean_pmns_matrix()
        self.assertAlmostEqual(abs(mixing[1, 0]), abs(mixing[2, 0]), places=14)
        np.testing.assert_allclose(mixing.conj().T @ mixing, np.eye(3), atol=1e-14)
        jarlskog = (mixing[0, 0] * mixing[1, 1] * mixing[0, 1].conj() * mixing[1, 0].conj()).imag
        self.assertLess(-0.0315, jarlskog)
        self.assertLess(jarlskog, -0.0312)
        self.assertAlmostEqual(degrees(lean_pmns_parameters()[-1]), 289.23897, places=5)

    def test_zero_baseline_and_common_mass_shift(self) -> None:
        state = np.array([1, 1j, -0.5]) / 1.5
        splittings = np.array([0, 7.5e-5, 2.5e-3])
        for mixing in (pmns_matrix(), lean_pmns_matrix()):
            for antineutrino in (False, True):
                settings = {'energy_gev': 0.6, 'antineutrino': antineutrino, 'mixing': mixing}
                np.testing.assert_allclose(
                    vacuum_oscillate(state, splittings, distance_km=0, **settings), state, atol=1e-14,
                )
                evolved = vacuum_oscillate(state, splittings, distance_km=295, **settings)
                shifted = vacuum_oscillate(state, splittings + 0.1, distance_km=295, **settings)
                np.testing.assert_allclose(shifted, evolved, atol=1e-14)
                self.assertAlmostEqual(np.linalg.norm(evolved), 1, places=14)

    def test_cp_conjugate_appearance_with_identical_propagation_inputs(self) -> None:
        state = np.array([0, 1, 0])
        splittings = (0, 7.5e-5, 2.5e-3)
        settings = {'distance_km': 295, 'energy_gev': 0.6}
        cases = (
            ('Paper IV', pmns_matrix(), (0.05783342, 0.01808005, 0.92408653), (0.04117828, 0.01808005, 0.94074167)),
            ('Lean', lean_pmns_matrix(), (0.06180719, 0.01738593, 0.92080688), (0.03842242, 0.01738593, 0.94419165)),
        )
        for name, mixing, neutrino, antineutrino in cases:
            for conjugate, expected in ((False, neutrino), (True, antineutrino)):
                with self.subTest(mixing=name, antineutrino=conjugate):
                    probabilities = abs(vacuum_oscillate(
                        state, splittings, mixing=mixing, antineutrino=conjugate, **settings,
                    ))**2
                    np.testing.assert_allclose(probabilities, expected, atol=5e-9, rtol=0)
                    self.assertAlmostEqual(sum(probabilities), 1, places=14)
