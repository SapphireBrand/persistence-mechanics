"""Paper II's finite-spacing Abelian Wilson action on the D4 root lattice.

Each of the 192 ordered root pairs at a site gives a triangle. In the
full lattice sum each unoriented triangle occurs at its three vertices
in both orientations. Divide by six, then by cell volume 2 h^4 for the
local density in Eq. (37). The supplied links already include the phase
at spacing h. Beta is a supplied action coefficient.
"""

from collections.abc import Callable, Iterator, Mapping
from functools import partial
from itertools import product
from math import fsum, isfinite

from pmk_gauge_plaquette import loop_holonomy, rephase_connection, wilson_score


D4Point = tuple[int, int, int, int]
D4Link = tuple[D4Point, D4Point]
LinkField = Mapping[D4Link, complex]
D4_ROOTS = tuple((x, y, z, w) for x, y, z, w in product((-1, 0, 1), repeat=4)
                 if x*x + y*y + z*z + w*w == 2)
ORDERED_TRIANGLES = tuple((a, b) for a, b in product(D4_ROOTS, repeat=2)
                          if sum(x*y for x, y in zip(a, b, strict=True)) == 1)
TRIANGLE_MULTIPLICITY = 6
D4_CELL_VOLUME = 2


def _step(site: D4Point, direction: D4Point, side: int | None) -> D4Point:
    x, y, z, w = site
    dx, dy, dz, dw = direction
    if side is None:
        return x + dx, y + dy, z + dz, w + dw
    return (x + dx) % side, (y + dy) % side, (z + dz) % side, (w + dw) % side


def _opposite(direction: D4Point) -> D4Point:
    x, y, z, w = direction
    return -x, -y, -z, -w


def _check_period(side: int) -> None:
    # An even period preserves the D4 parity constraint. At period two,
    # distinct root directions can alias the same neighbor.
    if side < 4 or side % 2:
        raise ValueError('The D4 period must be even and at least four.')


def d4_sites(side: int) -> Iterator[D4Point]:
    """The even-sum sites of the periodic D4 lattice."""
    _check_period(side)
    return ((x, y, z, w) for x, y, z, w in product(range(side), repeat=4)
            if (x + y + z + w) % 2 == 0)


def _ordered_score_sum(links: LinkField, origin: D4Point, step: Callable[[D4Point, D4Point], D4Point]) -> float:
    scores = []
    for a, b in ORDERED_TRIANGLES:
        middle = _step(b, _opposite(a), None)
        edges = ((origin, a), (step(origin, a), middle), (step(origin, b), _opposite(b)))
        phase = loop_holonomy(links, edges, step=step, reverse_direction=_opposite)
        scores.append(wilson_score(phase))
    return fsum(scores)


def triangle_action(links: LinkField, *, side: int, beta: float) -> float:
    """Sum beta times the Wilson score once per unoriented periodic triangle."""
    if not isfinite(beta) or beta < 0:
        raise ValueError('Beta must be finite and nonnegative.')
    step = partial(_step, side=side)
    return (beta / TRIANGLE_MULTIPLICITY) * fsum(_ordered_score_sum(links, site, step) for site in d4_sites(side))


def triangle_action_density(
    links: LinkField, origin: D4Point, *, beta: float, spacing: float, side: int | None = None,
) -> float:
    """Return the Eq. (37) local density from the links around one D4 site."""
    if not isfinite(beta) or beta < 0:
        raise ValueError('Beta must be finite and nonnegative.')
    if not isfinite(spacing) or spacing <= 0:
        raise ValueError('Spacing must be finite and positive.')
    if sum(origin) % 2:
        raise ValueError('The D4 site must have even coordinate sum.')
    if side is not None:
        _check_period(side)
        origin = _step(origin, (0, 0, 0, 0), side)
    step = partial(_step, side=side)
    volume = D4_CELL_VOLUME * spacing**4
    return (beta / (TRIANGLE_MULTIPLICITY * volume)) * _ordered_score_sum(links, origin, step)


def rephase_d4_links(
    links: LinkField, frames: Mapping[D4Point, complex], *, side: int | None = None,
) -> dict[D4Link, complex]:
    """Change the local U(1) frames on the D4 lattice."""
    if side is not None:
        _check_period(side)
    return rephase_connection(links, frames, step=partial(_step, side=side))
