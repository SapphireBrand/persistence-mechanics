"""Paper II's ordered gauge loop for links in a supplied unitary representation."""

from collections.abc import Callable, Mapping, Sequence
from functools import partial

import numpy as np
from numpy.typing import ArrayLike

from pmk_duplex_schedule import Direction, neighbor
from pmk_gauge_plaquette import GaugeLink, Link, Point, plaquette_links, require_closed_loop
from pmk_link_schedule import opposite
from pmk_plaquette import ORIGIN, ROUTES, SIDE


_UNITARY_TOLERANCE = 1e-12


def _unitary_matrix(value: ArrayLike, *, dimension: int | None = None) -> np.ndarray:
    matrix = np.asarray(value, dtype=complex)
    if matrix.ndim != 2 or not matrix.shape[0] or matrix.shape[0] != matrix.shape[1]:
        raise ValueError('Gauge links and frames must be nonempty square matrices.')
    if dimension is not None and matrix.shape != (dimension, dimension):
        raise ValueError('Gauge links and frames must use the same dimension.')
    if not np.isfinite(matrix).all() or not np.allclose(
        matrix.conj().T @ matrix, np.eye(matrix.shape[0]), atol=_UNITARY_TOLERANCE, rtol=0,
    ):
        raise ValueError('Gauge links and frames must be unitary.')
    return matrix


def matrix_loop_holonomy(
    links: Mapping[GaugeLink[Point], ArrayLike], edges: Sequence[GaugeLink[Point]], *,
    step: Callable[[Point, Point], Point], reverse_direction: Callable[[Point], Point],
) -> np.ndarray:
    """Return U_xy @ U_yz @ ... @ U_wx in the frame of the starting site."""
    require_closed_loop(edges, step=step)
    product = None
    dimension = None
    for edge in edges:
        source, direction = edge
        reverse = (step(source, direction), reverse_direction(direction))
        if edge in links:
            link = _unitary_matrix(links[edge], dimension=dimension)
            if reverse in links:
                backward = _unitary_matrix(links[reverse], dimension=link.shape[0])
                if not np.allclose(link, backward.conj().T, atol=_UNITARY_TOLERANCE, rtol=0):
                    raise ValueError('Opposite orientations of a matrix link must be adjoints.')
        else:
            link = _unitary_matrix(links[reverse], dimension=dimension).conj().T
        dimension = link.shape[0]
        product = link if product is None else product @ link
    assert product is not None  # A validated loop has at least one edge.
    return product


def matrix_plaquette_holonomy(
    links: Mapping[Link, ArrayLike], *, origin: Direction = ORIGIN,
    routes: Mapping[str, tuple[Direction, Direction]] = ROUTES, side: int | None = SIDE,
) -> np.ndarray:
    """Use the existing two-route plaquette with ordered matrix multiplication."""
    edges = plaquette_links(origin, routes, side=side)
    return matrix_loop_holonomy(links, edges, step=partial(neighbor, side=side), reverse_direction=opposite)


def change_matrix_link_frames(
    links: Mapping[GaugeLink[Point], ArrayLike], frames: Mapping[Point, ArrayLike], *,
    step: Callable[[Point, Point], Point],
) -> dict[GaugeLink[Point], np.ndarray]:
    """Apply g_x @ U_xy @ g_y† to the supplied oriented links."""
    unitary_frames = {site: _unitary_matrix(frame) for site, frame in frames.items()}
    transformed = {}
    for (site, direction), value in links.items():
        link = _unitary_matrix(value)
        start, end = unitary_frames[site], unitary_frames[step(site, direction)]
        if start.shape != link.shape or end.shape != link.shape:
            raise ValueError('Gauge links and frames must use the same dimension.')
        transformed[site, direction] = start @ link @ end.conj().T
    return transformed


def matrix_wilson_score(holonomy: ArrayLike) -> float:
    """Evaluate 1 - Re(tr(U))/d, using its equivalent squared-norm form."""
    matrix = _unitary_matrix(holonomy)
    dimension = matrix.shape[0]
    delta = np.eye(dimension) - matrix
    return float(np.vdot(delta, delta).real / (2 * dimension))
