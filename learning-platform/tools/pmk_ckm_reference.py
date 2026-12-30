"""Unitary realization of Paper IV's uniform CKM reference contribution.

Each mixing carrier has three orthogonal reference modes, one for each
tier. After CKM, rotate each active amplitude with its reference. An
empty reference then receives 1/688 of the active input norm squared.
Keeping all reference amplitudes also preserves relative phases.
"""

from collections.abc import Mapping, Set
from math import sqrt
from typing import NamedTuple

import numpy as np

from pmk_actual_root_repair import Carrier
from pmk_ckm import CKMCrossing, STERILE_WEIGHT, ckm_matrix, ckm_transfer, undo_ckm_transfer
from pmk_flavor_crossing import PAPER_VACUUM_IMPEDANCE, flavor_rotation_matrix, rotate_flavor_amplitudes
from pmk_walk_reference_protocol import Amplitudes, WALK_CARRIERS


REFERENCE_AMPLITUDE = sqrt(STERILE_WEIGHT)
TierAmplitudes = dict[int, dict[Carrier, complex]]


class CKMReferenceCrossing(NamedTuple):
    active: CKMCrossing
    reference: TierAmplitudes


def ckm_reference_matrix(vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE) -> np.ndarray:
    """Return the six-mode unitary in active-then-reference order."""
    matrix = ckm_matrix(vacuum_impedance)
    identity = np.eye(3)
    (aa, ar), (ra, rr) = flavor_rotation_matrix(REFERENCE_AMPLITUDE)
    return np.block([[aa * matrix, ar * identity], [ra * matrix, rr * identity]])


def _rotate_reference(
    active: Mapping[int, Amplitudes], reference: Mapping[int, Amplitudes],
    identity_carriers: Set[Carrier], amplitude: float,
) -> tuple[TierAmplitudes, TierAmplitudes]:
    if active.keys() != {0, 1, 2} or reference.keys() != active.keys():
        raise ValueError('Supply the three active tiers and their three reference slots.')
    mixing_carriers = WALK_CARRIERS - identity_carriers
    if any(not block.keys() <= mixing_carriers for block in reference.values()):
        raise ValueError('The reference slots accept only carriers that participate in CKM mixing.')

    active_output, reference_output = {}, {}
    for tier, block in active.items():
        moving = {label: value for label, value in block.items() if label in mixing_carriers}
        stationary = {label: value for label, value in block.items() if label not in mixing_carriers}
        updated, reference_output[tier] = rotate_flavor_amplitudes(moving, reference[tier], amplitude)
        active_output[tier] = stationary | updated
    return active_output, reference_output


def ckm_reference_transfer(
    amplitudes: Mapping[int, Amplitudes], reference: Mapping[int, Amplitudes],
    fine_words: tuple[int, int, int], records: tuple[int, ...],
    *, scale: int, identity_carriers: Set[Carrier], vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE,
) -> CKMReferenceCrossing:
    """Apply the CKM crossings, then coherently exchange amplitude with the reference."""
    crossed = ckm_transfer(amplitudes, fine_words, records, scale=scale,
                           identity_carriers=identity_carriers, vacuum_impedance=vacuum_impedance)
    active, carried = _rotate_reference(crossed.amplitudes, reference, identity_carriers, REFERENCE_AMPLITUDE)
    return CKMReferenceCrossing(crossed._replace(amplitudes=active), carried)


def undo_ckm_reference_transfer(
    crossing: CKMReferenceCrossing, *, scale: int, identity_carriers: Set[Carrier],
    vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE,
) -> tuple[TierAmplitudes, TierAmplitudes, tuple[int, ...], tuple[int, ...]]:
    """Undo the reference rotation and recover the CKM inputs and mismatch records."""
    active, reference = _rotate_reference(crossing.active.amplitudes, crossing.reference,
                                          identity_carriers, -REFERENCE_AMPLITUDE)
    restored, fine_words, records = undo_ckm_transfer(
        crossing.active._replace(amplitudes=active), scale=scale,
        identity_carriers=identity_carriers, vacuum_impedance=vacuum_impedance,
    )
    return restored, reference, fine_words, records
