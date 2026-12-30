from functools import partial
from unittest import TestCase

import numpy as np

from pmk_duplex_schedule import neighbor
from pmk_gauge_plaquette import plaquette_holonomy, plaquette_links, wilson_score
from pmk_link_schedule import opposite
from pmk_matrix_gauge_plaquette import (
    change_matrix_link_frames,
    matrix_loop_holonomy,
    matrix_plaquette_holonomy,
    matrix_wilson_score,
)
from pmk_plaquette import ORIGIN, SIDE


def random_special_unitary(rng: np.random.Generator, dimension: int) -> np.ndarray:
    shape = (dimension, dimension)
    matrix, _ = np.linalg.qr(rng.normal(size=shape) + 1j * rng.normal(size=shape))
    matrix[:, 0] /= np.linalg.det(matrix)
    return matrix


class MatrixGaugePlaquetteTests(TestCase):
    def test_noncommuting_product_and_local_gauge_covariance(self) -> None:
        rng = np.random.default_rng(43)
        edges = plaquette_links()
        step = partial(neighbor, side=SIDE)
        for dimension in (2, 3):
            with self.subTest(dimension=dimension):
                a, b, c, d = (random_special_unitary(rng, dimension) for _ in edges)
                links = dict(zip(edges, (a, b, c, d), strict=True))
                frames = {site: random_special_unitary(rng, dimension) for site, _ in edges}
                before = matrix_plaquette_holonomy(links)
                np.testing.assert_allclose(before, a @ b @ c @ d, atol=1e-14, rtol=0)
                self.assertGreater(np.linalg.norm(before - b @ a @ c @ d), 0.1)
                self.assertGreater(np.linalg.norm(frames[ORIGIN] @ before - before @ frames[ORIGIN]), 0.1)

                transformed = change_matrix_link_frames(links, frames, step=step)
                after = matrix_plaquette_holonomy(transformed)
                base_frame = frames[ORIGIN]
                np.testing.assert_allclose(after, base_frame @ before @ base_frame.conj().T, atol=1e-14, rtol=0)
                self.assertAlmostEqual(matrix_wilson_score(after), matrix_wilson_score(before), places=13)
                self.assertAlmostEqual(matrix_wilson_score(before), 1 - np.trace(before).real / dimension,
                                       places=13)

    def test_reverse_links_use_adjoints(self) -> None:
        rng = np.random.default_rng(18)
        edges = plaquette_links()
        step = partial(neighbor, side=SIDE)
        links = {edge: random_special_unitary(rng, 2) for edge in edges}
        reverse_links = {(step(site, direction), opposite(direction)): value.conj().T
                         for (site, direction), value in links.items()}
        forward = matrix_plaquette_holonomy(links)
        np.testing.assert_allclose(matrix_plaquette_holonomy(reverse_links), forward, atol=1e-14, rtol=0)
        reversed_edges = tuple(reversed(tuple(reverse_links)))
        backward = matrix_loop_holonomy(links, reversed_edges, step=step, reverse_direction=opposite)
        np.testing.assert_allclose(backward, forward.conj().T, atol=1e-14, rtol=0)
        self.assertAlmostEqual(matrix_wilson_score(backward), matrix_wilson_score(forward), places=14)

        inconsistent = links | dict.fromkeys(reverse_links, np.eye(2))
        with self.assertRaisesRegex(ValueError, 'must be adjoints'):
            matrix_plaquette_holonomy(inconsistent)

    def test_one_dimensional_links_match_the_scalar_plaquette(self) -> None:
        edges = plaquette_links()
        phases = dict(zip(edges, np.exp(1j * np.array((0.2, 0.3, -0.1, 0.6))), strict=True))
        scalar = plaquette_holonomy(phases)
        matrix = matrix_plaquette_holonomy({edge: [[phase]] for edge, phase in phases.items()})
        np.testing.assert_allclose(matrix, [[scalar]], atol=1e-14, rtol=0)
        self.assertAlmostEqual(matrix_wilson_score(matrix), wilson_score(scalar), places=14)

    def test_rejects_invalid_links_and_open_paths(self) -> None:
        edges = plaquette_links()
        links = dict.fromkeys(edges, np.eye(2))
        with self.assertRaisesRegex(ValueError, 'same dimension'):
            matrix_plaquette_holonomy(links | {edges[1]: np.eye(3)})
        with self.assertRaisesRegex(ValueError, 'must be unitary'):
            matrix_plaquette_holonomy(links | {edges[1]: 2 * np.eye(2)})
        with self.assertRaisesRegex(ValueError, 'closed path'):
            matrix_loop_holonomy(links, edges[:-1], step=partial(neighbor, side=SIDE), reverse_direction=opposite)
