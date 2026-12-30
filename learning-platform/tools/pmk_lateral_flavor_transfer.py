"""Standalone Type I transfer for Paper IV's adjacent u/s example.

Use s12 = pi/(16 - 2) from Eq. (4) as the sine of a real two-flavor
rotation. The caller identifies two protected carrier labels in the
prototype vector chart. They stay at their original endpoints. The
existing reversible crossing handles the active handoff and transports
the mismatch record. This chooses a local realization of the coefficient.
"""

from collections.abc import Mapping, Set
from math import pi, sqrt

from pmk_actual_root_repair import Carrier
from pmk_flavor_crossing import RECEIVER, SOURCE, flavor_crossing, undo_flavor_crossing
from pmk_interface_crossing import InterfaceCrossing
from pmk_walk_reference_protocol import Amplitudes


# The source/receiver convention follows the two-site handoff.
UP, STRANGE = SOURCE, RECEIVER
S12 = pi / (16 - 2)
C12 = sqrt(1 - S12**2)


def lateral_flavor_transfer(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, scale: int, identity_carriers: Set[Carrier],
) -> InterfaceCrossing:
    """Apply the Type I rotation and retain both flavor outputs and the FIFO exit."""
    return flavor_crossing(amplitudes, fine_word, records, scale=scale,
                           identity_carriers=identity_carriers, mixing_amplitude=S12)


def undo_lateral_flavor_transfer(
    crossing: InterfaceCrossing, *, scale: int, identity_carriers: Set[Carrier],
) -> tuple[dict[int, dict[Carrier, complex]], int, tuple[int, ...]]:
    """Reverse the Type I rotation and the underlying remainder crossing."""
    return undo_flavor_crossing(crossing, scale=scale, identity_carriers=identity_carriers, mixing_amplitude=S12)
