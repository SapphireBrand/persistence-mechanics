"""Standalone Type III up-to-bottom transfer, Paper IV Eq. (6).

Port 1 represents up and port 0 represents bottom. The shared crossing
acts directly on these two ports in one invocation. It uses the paper's
s13 as a real mixing amplitude in the standalone phase convention.
"""

from collections.abc import Mapping, Set
from math import isfinite, pi

from pmk_actual_root_repair import Carrier
from pmk_flavor_crossing import PAPER_VACUUM_IMPEDANCE, RECEIVER, SOURCE, flavor_crossing, undo_flavor_crossing
from pmk_interface_crossing import InterfaceCrossing
from pmk_walk_reference_protocol import Amplitudes


UP, BOTTOM = SOURCE, RECEIVER


def direct_flavor_transfer_amplitude(vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE) -> float:
    """Evaluate s13 = 1/(2 * vacuum impedance + pi)."""
    if not isfinite(vacuum_impedance) or vacuum_impedance <= 0:
        raise ValueError('The vacuum impedance must be finite and positive.')
    return 0.5 / (vacuum_impedance + pi / 2)


def direct_flavor_transfer(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, scale: int, identity_carriers: Set[Carrier], vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE,
) -> InterfaceCrossing:
    """Rotate the up and bottom ports directly, with one mismatch record."""
    return flavor_crossing(amplitudes, fine_word, records, scale=scale, identity_carriers=identity_carriers,
                           mixing_amplitude=direct_flavor_transfer_amplitude(vacuum_impedance))


def undo_direct_flavor_transfer(
    crossing: InterfaceCrossing, *, scale: int, identity_carriers: Set[Carrier],
    vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE,
) -> tuple[dict[int, dict[Carrier, complex]], int, tuple[int, ...]]:
    """Restore both ports, the original word, and its previous FIFO."""
    return undo_flavor_crossing(crossing, scale=scale, identity_carriers=identity_carriers,
                                mixing_amplitude=direct_flavor_transfer_amplitude(vacuum_impedance))
