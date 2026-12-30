"""Continuum comparison for a pseudoscalar pion at rest."""

from itertools import product
from math import cos, hypot, isfinite, pi, sin, sqrt
from typing import NamedTuple
from unittest import TestCase

from pmk_muon_decay import FourMomentum
from pmk_pion_transition import NEUTRAL_PION_MASS_MEV


class TwoPhotonPolarization(NamedTuple):
    # Both momentum modes use these same physical transverse axes. In this
    # convention the two-photon amplitudes are ordered uu, uv, vu, vv.
    u: tuple[float, float, float]
    v: tuple[float, float, float]
    amplitudes: tuple[complex, complex, complex, complex]

    def linear_probabilities(self, first_angle: float, second_angle: float) -> tuple[float, ...]:
        """Evaluate both analyzer outcomes per photon, with angles in radians.

        Order: parallel/parallel, parallel/perpendicular,
        perpendicular/parallel, perpendicular/perpendicular. This projects
        the joint amplitudes before taking squared magnitudes.
        """
        a, b = cos(first_angle), sin(first_angle)
        c, d = cos(second_angle), sin(second_angle)
        uu, uv, vu, vv = self.amplitudes
        return tuple(
            abs(x * (z * uu + w * uv) + y * (z * vu + w * vv))**2
            for x, y in ((a, b), (-b, a)) for z, w in ((c, d), (-d, c))
        )


def pseudoscalar_polarization(axis: tuple[float, float, float]) -> TwoPhotonPolarization:
    """Build the antisymmetric amplitudes in a shared transverse basis.

    The caller supplies the unit direction of the first momentum mode.
    The rest-frame pseudoscalar amplitude is proportional to the axis
    dotted with the cross product of the two polarization vectors.
    """
    # Project the least-aligned Cartesian axis into the transverse plane.
    ref = min(range(3), key=lambda i: abs(axis[i]))
    transverse = tuple(float(i == ref) - axis[ref] * component for i, component in enumerate(axis))
    length = hypot(*transverse)
    ux, uy, uz = (component / length for component in transverse)
    x, y, z = axis
    v = (y * uz - z * uy, z * ux - x * uz, x * uy - y * ux)
    weight = 1 / sqrt(2)
    return TwoPhotonPolarization((ux, uy, uz), v, (0j, weight, -weight, 0j))


def rest_frame_photons(
    direction: tuple[float, float, float], *, mass_mev: float = NEUTRAL_PION_MASS_MEV,
) -> tuple[tuple[FourMomentum, FourMomentum], TwoPhotonPolarization]:
    if not isfinite(mass_mev) or mass_mev <= 0:
        raise ValueError('The pion mass must be finite and positive.')
    length = hypot(*direction)
    if len(direction) != 3 or not isfinite(length) or length == 0:
        raise ValueError('Supply a finite, nonzero three-dimensional photon direction.')
    energy = mass_mev / 2
    axis = tuple(component / length for component in direction)
    spatial = tuple(energy * component for component in axis)
    photons = (
        FourMomentum(energy, *spatial),
        FourMomentum(energy, *(-component for component in spatial)),
    )
    return photons, pseudoscalar_polarization(axis)


class PionTwoPhotonComparisonTests(TestCase):
    def test_back_to_back_momenta_and_transverse_joint_state(self) -> None:
        for direction in ((1, 0, 0), (2, -3, 6)):
            with self.subTest(direction=direction):
                photons, polarization = rest_frame_photons(direction)
                for photon in photons:
                    self.assertEqual(photon.energy, NEUTRAL_PION_MASS_MEV / 2)
                    self.assertAlmostEqual(photon.mass_squared, 0, places=10)
                self.assertEqual(tuple(map(sum, zip(*photons, strict=True))), (NEUTRAL_PION_MASS_MEV, 0, 0, 0))
                self.assertEqual(polarization.amplitudes, (0j, 1 / sqrt(2), -1 / sqrt(2), 0j))
                self.assertAlmostEqual(sum(abs(value)**2 for value in polarization.amplitudes), 1.0)
                for transverse in (polarization.u, polarization.v):
                    self.assertAlmostEqual(hypot(*transverse), 1.0)
                    for photon in photons:
                        self.assertAlmostEqual(sum(a * b for a, b in zip(photon[1:], transverse, strict=True)), 0.0)
                self.assertAlmostEqual(sum(a * b for a, b in zip(polarization.u, polarization.v, strict=True)), 0.0)
        with self.assertRaisesRegex(ValueError, 'nonzero three-dimensional photon direction'):
            rest_frame_photons((0, 0, 0))

    def test_two_photon_analyzers_retain_relative_phase(self) -> None:
        _, polarization = rest_frame_photons((0, 0, 1))
        for common_angle, difference in product((0, pi / 4, 0.32), (0, pi / 7, pi / 4, pi / 2)):
            with self.subTest(common_angle=common_angle, difference=difference):
                pp, pq, qp, qq = polarization.linear_probabilities(common_angle, common_angle + difference)
                self.assertAlmostEqual(pp + qq, sin(difference)**2)
                self.assertAlmostEqual(pq + qp, 1 - sin(difference)**2)
                self.assertAlmostEqual(pp + pq, 0.5)
                self.assertAlmostEqual(pp + qp, 0.5)
        # At 45 degrees equal analyzers still give opposite outcomes. An
        # incoherent mixture of uv and vu would instead give 1/2 same outcomes.
        same_a, _, _, same_b = polarization.linear_probabilities(pi / 4, pi / 4)
        self.assertAlmostEqual(same_a + same_b, 0.0)
