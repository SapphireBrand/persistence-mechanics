"""Trial U(1) backreaction for the corrected cubic Wilson split.

Advance the spinor using the current links. With the resulting spinor
held fixed, take one simultaneous gradient step in the link phases.
The trial cost is the sum of half the squared spinor mismatch across
each link and the Wilson score of each elementary plaquette, with
supplied weights. Both terms are invariant under local frame changes.
"""

from cmath import exp
from collections.abc import Mapping
from functools import partial
from itertools import combinations
from math import isfinite

import numpy as np

from pmk_bound_clock import RootRotation, periodic_spinor_field
from pmk_duplex_schedule import neighbor
from pmk_gauge_plaquette import Link, loop_holonomy, plaquette_links, unit_phase
from pmk_link_schedule import opposite
from pmk_wilson_split import CUBIC_AXES, wilson_split_program


def cubic_identity_links(side: int) -> dict[Link, complex]:
    """Create the unit connection on the positive-axis links of a periodic cube."""
    if side < 2:
        raise ValueError('The periodic cube must have at least two sites per axis.')
    return {(site, axis): 1 + 0j for site in np.ndindex((side,) * 3) for axis in CUBIC_AXES}


def gauge_walk_step(
    field: np.ndarray, links: Mapping[Link, complex], tau: float, *, link_step: float,
    matter_strength: float = 1.0, plaquette_strength: float = 1.0,
) -> tuple[np.ndarray, dict[Link, complex]]:
    """Return the advanced field and U(1) connection for one trial walk step."""
    state = periodic_spinor_field(field)
    side = state.shape[0]
    if state.shape[:3] != (side,) * 3 or side < 2 or not np.all(np.isfinite(state)):
        raise ValueError('Supply a finite spinor field on a periodic cube of side at least two.')
    if not isfinite(tau) or not all(isfinite(x) and x >= 0
                                  for x in (link_step, matter_strength, plaquette_strength)):
        raise ValueError('Supply a finite walk angle and finite nonnegative link parameters.')
    if links.keys() != cubic_identity_links(side).keys():
        raise ValueError('Supply one gauge link for every site and positive cubic axis.')
    connection = {edge: unit_phase(value) for edge, value in links.items()}

    for operation in wilson_split_program(tau):
        if isinstance(operation, RootRotation):
            axis = operation.displacement
            phases = np.array([connection[site, axis] for site in np.ndindex((side,) * 3)])
            state = operation.apply_periodic(state, link_phases=phases.reshape((side,) * 3))
        else:
            state = operation.apply_periodic(state)

    return state, _advance_links(state, connection, side, link_step, matter_strength, plaquette_strength)


def _advance_links(
    state: np.ndarray, links: Mapping[Link, complex], side: int, link_step: float,
    matter_strength: float, plaquette_strength: float,
) -> dict[Link, complex]:
    step = partial(neighbor, side=side)
    gradient = {
        (site, axis): matter_strength * np.vdot(state[site], phase * state[step(site, axis)]).imag
        for (site, axis), phase in links.items()
    }
    for a, b in combinations(CUBIC_AXES, 2):
        routes = {'A': (a, b), 'B': (b, a)}
        for site in np.ndindex((side,) * 3):
            edges = plaquette_links(site, routes, side=side)
            holonomy = loop_holonomy(links, edges, step=step, reverse_direction=opposite)
            slope = plaquette_strength * holonomy.imag
            # Route A uses positive links. The reversed route B uses their
            # conjugates, so its derivatives have the opposite sign.
            for edge in edges[:2]:
                gradient[edge] += slope
            for source, direction in edges[2:]:
                gradient[step(source, direction), opposite(direction)] -= slope
    return {edge: unit_phase(phase * exp(-1j * link_step * gradient[edge])) for edge, phase in links.items()}
