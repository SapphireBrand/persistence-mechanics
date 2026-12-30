"""Trial lossless impedance matching for Paper III's interface crossing.

Each moving carrier has a flux-normalized port on each side. Site 1 is
left and site 0 is right, following TwoSiteHandoff. The two impedances
are supplied positive real numbers. The interface reflects and transmits
coherently while the existing FIFO retains the integer mismatch.
"""

from collections.abc import Mapping
from math import isfinite, sqrt
from typing import NamedTuple

from pmk_actual_root_repair import Carrier
from pmk_interface_crossing import InterfaceCrossing, interface_crossing, undo_interface_crossing
from pmk_walk_reference_protocol import Amplitudes, WALK_CARRIERS


LEFT, RIGHT = 1, 0


class ImpedanceCoefficients(NamedTuple):
    reflection: float
    transmission: float


def impedance_coefficients(left: float, right: float) -> ImpedanceCoefficients:
    """Return left-incident reflection and symmetric flux-normalized transmission."""
    if not all(isfinite(value) and value > 0 for value in (left, right)):
        raise ValueError('Both impedances must be finite and positive.')
    scale = max(left, right)
    zl, zr = left / scale, right / scale
    denominator = zl + zr
    reflection = (zr - zl) / denominator
    transmission = 2 * (sqrt(left) / sqrt(scale)) * (sqrt(right) / sqrt(scale)) / denominator
    return ImpedanceCoefficients(reflection, transmission)


def _mix_arrivals(
    amplitudes: Mapping[int, Amplitudes], reflection: float, transmission: float,
) -> dict[int, dict[Carrier, complex]]:
    """Rotate the bypass arrivals into the reflected and transmitted outputs."""
    left, right = dict(amplitudes[LEFT]), dict(amplitudes[RIGHT])
    for carrier in WALK_CARRIERS & (left.keys() | right.keys()):
        incoming_right, incoming_left = left.get(carrier, 0), right.get(carrier, 0)
        left[carrier] = transmission * incoming_right + reflection * incoming_left
        right[carrier] = transmission * incoming_left - reflection * incoming_right
    return {LEFT: left, RIGHT: right}


def impedance_crossing(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, scale: int, left_impedance: float, right_impedance: float,
) -> InterfaceCrossing:
    """Apply the reversible crossing with a lossless scattering step at the two ports."""
    r, t = impedance_coefficients(left_impedance, right_impedance)
    crossed = interface_crossing(amplitudes, fine_word, records, scale=scale, exchange=False)
    if r == 0:
        return crossed
    return crossed._replace(amplitudes=_mix_arrivals(crossed.amplitudes, r, t))


def undo_impedance_crossing(
    crossing: InterfaceCrossing, *, scale: int, left_impedance: float, right_impedance: float,
) -> tuple[dict[int, dict[Carrier, complex]], int, tuple[int, ...]]:
    """Undo the port mixing, then restore the crossing and its mismatch records."""
    r, t = impedance_coefficients(left_impedance, right_impedance)
    if r != 0:
        crossing = crossing._replace(amplitudes=_mix_arrivals(crossing.amplitudes, -r, t))
    return undo_interface_crossing(crossing, scale=scale, exchange=False)
