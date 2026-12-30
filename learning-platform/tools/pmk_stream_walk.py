"""Paper II's two-channel stream walks (Section IV.A–C).

The state maps sites to complex amplitudes for channels 0 and 1. The
supplied permutation maps each site to its right neighbor (Lean's
DiscreteEvolution.step uses the cyclic successor). Both walks use the
real rotation C(theta) from Doubling.lean as their on-site coin.
"""

from collections.abc import Mapping
from math import cos, sin

from pmk_walk_reference_protocol import Site, shift_stream


Channels = tuple[complex, complex]


def rotation_coin(state: Mapping[Site, Channels], angle: float) -> dict[Site, Channels]:
    """Apply C(angle) independently at every site."""
    cosine, sine = cos(angle), sin(angle)
    return {site: (cosine * right - sine * left, sine * right + cosine * left)
            for site, (right, left) in state.items()}


def one_coin_stream_update(
    state: Mapping[Site, Channels], forward: Mapping[Site, Site], theta: float,
) -> dict[Site, Channels]:
    """Rotate, then stream channel 0 right and channel 1 left (S C)."""
    coined = rotation_coin(state, theta)
    rightward = shift_stream(coined, forward)
    return {site: (rightward[site][0], coined[forward[site]][1]) for site in coined}


def two_coin_partial_stream_update(
    state: Mapping[Site, Channels], forward: Mapping[Site, Site], a: float, b: float,
) -> dict[Site, Channels]:
    """Execute TwinTests.Wp in order: right shift, C(a), left shift, C(b).

    The first shift moves channel 0 alone. The second moves channel 1
    alone. For the paper's tuning choose a = mu - r and b = r.
    """
    rightward = shift_stream(state, forward)
    after_right = {site: (rightward[site][0], left) for site, (_, left) in state.items()}
    after_first_coin = rotation_coin(after_right, a)
    after_left = {site: (right, after_first_coin[forward[site]][1])
                  for site, (right, _) in after_first_coin.items()}
    return rotation_coin(after_left, b)
