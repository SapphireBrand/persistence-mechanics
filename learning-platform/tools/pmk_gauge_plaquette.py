"""Paper II's Abelian plaquette holonomy and Wilson score (Section V.A–B).

A link keyed by (x, direction) ends at y and represents U_xy, which
transports an amplitude at y into the frame at x. Under local phase
changes it becomes g_x U_xy conjugate(g_y). Multiplying the four factors
in route order telescopes the intermediate frames around the closed loop.
"""

from collections.abc import Callable, Mapping, Sequence
from math import isclose, prod
from typing import Hashable, TypeVar

from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import opposite
from pmk_plaquette import ORIGIN, ROUTES, SIDE


Link = tuple[Direction, Direction]
Point = TypeVar('Point', bound=Hashable)
GaugeLink = tuple[Point, Point]


def unit_phase(value: complex) -> complex:
    """Validate a U(1) phase and remove roundoff in its magnitude."""
    magnitude = abs(value)
    if not isclose(magnitude, 1.0, rel_tol=1e-12):
        raise ValueError('Gauge links and local frames must be unit complex phases.')
    return value / magnitude


def plaquette_links(
    origin: Direction = ORIGIN, routes: Mapping[str, tuple[Direction, Direction]] = ROUTES,
    *, side: int | None = SIDE,
) -> tuple[Link, ...]:
    """Use route A out and route B in reverse to identify the four oriented links."""
    route_a, route_b = routes['A'], routes['B']
    if len(route_a) != 2 or len(route_b) != 2:
        raise ValueError('A plaquette needs two hops on each route.')
    if side is not None and side <= 0:
        raise ValueError('The periodic lattice side must be positive.')

    site = origin if side is None else tuple(coordinate % side for coordinate in origin)
    start = site
    edges = []
    for direction in (*route_a, *(opposite(d) for d in reversed(route_b))):
        edges.append((site, direction))
        site = neighbor(site, direction, side)
    if site != start:
        raise ValueError('The two routes must meet at the same site.')
    return tuple(edges)


def _oriented_phase(
    links: Mapping[GaugeLink[Point], complex], edge: GaugeLink[Point],
    step: Callable[[Point, Point], Point], reverse_direction: Callable[[Point], Point],
) -> complex:
    source, direction = edge
    reverse = (step(source, direction), reverse_direction(direction))
    if edge in links:
        phase = unit_phase(links[edge])
        if reverse in links and abs(phase - unit_phase(links[reverse]).conjugate()) > 1e-12:
            raise ValueError('Opposite orientations of a gauge link must be conjugates.')
        return phase
    return unit_phase(links[reverse]).conjugate()


def loop_holonomy(
    links: Mapping[GaugeLink[Point], complex], edges: Sequence[GaugeLink[Point]], *,
    step: Callable[[Point, Point], Point], reverse_direction: Callable[[Point], Point],
) -> complex:
    """Multiply an ordered closed path, resolving reversed links by conjugation."""
    require_closed_loop(edges, step=step)
    return prod((_oriented_phase(links, edge, step, reverse_direction) for edge in edges), start=1 + 0j)


def require_closed_loop(
    edges: Sequence[GaugeLink[Point]], *, step: Callable[[Point, Point], Point],
) -> None:
    """Validate the shared oriented path representation for gauge loops."""
    if not edges or any(step(site, direction) != next_site
                        for (site, direction), (next_site, _) in zip(edges, (*edges[1:], edges[0]), strict=True)):
        raise ValueError('Gauge loop edges must form a closed path in traversal order.')


def plaquette_holonomy(
    links: Mapping[Link, complex], *, origin: Direction = ORIGIN,
    routes: Mapping[str, tuple[Direction, Direction]] = ROUTES, side: int | None = SIDE,
) -> complex:
    """Multiply the oriented links around the existing two-route plaquette."""
    edges = plaquette_links(origin, routes, side=side)
    return loop_holonomy(links, edges, step=lambda x, d: neighbor(x, d, side), reverse_direction=opposite)


def rephase_links(
    links: Mapping[Link, complex], frames: Mapping[Direction, complex], *, side: int | None = SIDE,
) -> dict[Link, complex]:
    """Apply g_x U_xy conjugate(g_y) using the supplied frame at each endpoint."""
    return rephase_connection(links, frames, step=lambda x, d: neighbor(x, d, side))


def rephase_connection(
    links: Mapping[GaugeLink[Point], complex], frames: Mapping[Point, complex], *,
    step: Callable[[Point, Point], Point],
) -> dict[GaugeLink[Point], complex]:
    """Apply the U(1) frame change on a supplied lattice."""
    unit_frames = {site: unit_phase(phase) for site, phase in frames.items()}
    return {
        (site, direction): unit_frames[site] * unit_phase(link)
        * unit_frames[step(site, direction)].conjugate()
        for (site, direction), link in links.items()
    }


def wilson_score(holonomy: complex) -> float:
    """Evaluate 1 − cos(theta), using |1 − U|²/2 near the identity as well."""
    return abs(1 - unit_phase(holonomy)) ** 2 / 2
