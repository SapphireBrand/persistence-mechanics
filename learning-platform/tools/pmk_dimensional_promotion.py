"""Standalone Type II charm-to-bottom promotion, Paper IV Eq. (5).

The two-port prototype uses the paper's |V_cb| as the rotation amplitude.
The identity-carrier map and mismatch scale are supplied to the crossing.
"""

from collections.abc import Mapping, Set
from math import isfinite, pi

from pmk_actual_root_repair import Carrier
from pmk_flavor_crossing import PAPER_VACUUM_IMPEDANCE, RECEIVER, SOURCE, flavor_crossing, undo_flavor_crossing
from pmk_interface_crossing import InterfaceCrossing
from pmk_walk_reference_protocol import Amplitudes


CHARM, BOTTOM = SOURCE, RECEIVER


def dimensional_promotion_amplitude(vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE) -> float:
    """Evaluate |V_cb| = (pi + 2)/(vacuum impedance - 4 pi)."""
    available_impedance = vacuum_impedance - 4 * pi
    if not isfinite(available_impedance) or available_impedance < pi + 2:
        raise ValueError('The adjusted vacuum impedance must be finite and at least pi + 2.')
    return (pi + 2) / available_impedance


def dimensional_promotion(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, scale: int, identity_carriers: Set[Carrier], vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE,
) -> InterfaceCrossing:
    """Apply the Type II rotation and retain the two flavor ports and FIFO output."""
    return flavor_crossing(amplitudes, fine_word, records, scale=scale, identity_carriers=identity_carriers,
                           mixing_amplitude=dimensional_promotion_amplitude(vacuum_impedance))


def undo_dimensional_promotion(
    crossing: InterfaceCrossing, *, scale: int, identity_carriers: Set[Carrier],
    vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE,
) -> tuple[dict[int, dict[Carrier, complex]], int, tuple[int, ...]]:
    """Restore the inputs using the original impedance, scale, and identity map."""
    return undo_flavor_crossing(crossing, scale=scale, identity_carriers=identity_carriers,
                                mixing_amplitude=dimensional_promotion_amplitude(vacuum_impedance))
