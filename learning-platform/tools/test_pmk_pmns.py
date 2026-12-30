from math import degrees
from unittest import TestCase

import numpy as np

from pmk_pmns import NEUTRINO_CP_PHASE, flavor_to_mass, mass_to_flavor, pmns_matrix


class PMNSMixingTests(TestCase):
    def test_paper_iv_angles_and_cp_phase(self) -> None:
        mixing = pmns_matrix()
        s13_squared = abs(mixing[0, 2])**2
        c13_squared = 1 - s13_squared
        self.assertAlmostEqual(abs(mixing[0, 1])**2 / c13_squared, 0.309016994, places=9)
        self.assertAlmostEqual(abs(mixing[1, 2])**2 / c13_squared, 0.574799825, places=9)
        self.assertAlmostEqual(s13_squared, 0.021892058, places=9)
        self.assertAlmostEqual(degrees(NEUTRINO_CP_PHASE), 222.49223595, places=8)
        self.assertAlmostEqual((-np.angle(mixing[0, 2])) % (2 * np.pi), NEUTRINO_CP_PHASE, places=14)

    def test_mixing_preserves_norm_and_reverses_in_both_bases(self) -> None:
        state = np.array([1 + 2j, -3j, 0.5 - 1j])
        mixing = pmns_matrix()
        np.testing.assert_allclose(mixing.conj().T @ mixing, np.eye(3), atol=1e-14)
        for forward, inverse in ((mass_to_flavor, flavor_to_mass), (flavor_to_mass, mass_to_flavor)):
            mixed = forward(state)
            self.assertAlmostEqual(np.linalg.norm(mixed), np.linalg.norm(state), places=14)
            np.testing.assert_allclose(inverse(mixed), state, atol=1e-14)

    def test_conjugate_mixing_reverses(self) -> None:
        antineutrino_mixing = pmns_matrix().conj()
        state = np.array([0.5j, -1 + 2j, 3])
        mixed = antineutrino_mixing @ state
        np.testing.assert_allclose(antineutrino_mixing.conj().T @ mixed, state, atol=1e-14)
