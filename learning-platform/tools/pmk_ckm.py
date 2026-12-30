"""Paper IV's standalone CKM rotation and reversible carrier crossing.

The standard product is R23 U13 R12. Applied to a column, the Type I
factor runs first, the phased Type III factor second, and Type II last.
The rotation uses the raw three-flavor amplitudes. The paper's active
readout factor is available independently of the reversible crossing.
"""

from collections.abc import Mapping, Set
from math import atan2, sqrt
from typing import NamedTuple

import numpy as np

from pmk_actual_root_repair import Carrier
from pmk_dimensional_promotion import dimensional_promotion_amplitude
from pmk_direct_flavor_transfer import direct_flavor_transfer_amplitude
from pmk_flavor_crossing import (
    PAPER_VACUUM_IMPEDANCE, RECEIVER, SOURCE, FlavorRotation, flavor_crossing,
    three_flavor_matrix, three_flavor_program, undo_flavor_crossing,
)
from pmk_interface_crossing import InterfaceCrossing
from pmk_lateral_flavor_transfer import S12
from pmk_walk_reference_protocol import Amplitudes


CP_PHASE = atan2(5, 2)
STERILE_WEIGHT = 1 / (16 * 43)


class CKMCrossing(NamedTuple):
    amplitudes: dict[int, dict[Carrier, complex]]
    coarse_words: tuple[int, ...]
    outgoing_records: tuple[int, ...]
    records: tuple[int, ...]


def ckm_program(vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE) -> tuple[FlavorRotation, ...]:
    """Return the 12, 13, and 23 factors in execution order."""
    s13 = direct_flavor_transfer_amplitude(vacuum_impedance)
    s23 = dimensional_promotion_amplitude(vacuum_impedance) / sqrt(1 - s13**2)
    if s23 > 1:
        raise ValueError('The supplied impedance gives a CKM sine greater than one.')
    return three_flavor_program(S12, s13, s23, CP_PHASE)


def ckm_matrix(vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE) -> np.ndarray:
    """Return the raw unitary matrix, with rows (u,c,t) and columns (d,s,b)."""
    return three_flavor_matrix(ckm_program(vacuum_impedance))


def dressed_active_ckm(vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE) -> np.ndarray:
    """Apply the uniform temporal weight described before Eq. (9).

    The table in Eq. (10) prints the raw magnitude for V_cb, while the
    uniform factor printed in the text also scales that entry.
    """
    return sqrt(1 - STERILE_WEIGHT) * ckm_matrix(vacuum_impedance)


def ckm_transfer(
    amplitudes: Mapping[int, Amplitudes], fine_words: tuple[int, int, int], records: tuple[int, ...],
    *, scale: int, identity_carriers: Set[Carrier], vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE,
) -> CKMCrossing:
    """Apply the three crossings on tiers 0, 1, and 2, recording each FIFO exit."""
    if amplitudes.keys() != {0, 1, 2}:
        raise ValueError('Supply all three flavor tiers.')
    result = {tier: dict(block) for tier, block in amplitudes.items()}
    coarse_words, outgoing_records = [], []
    for (first, second, amplitude), fine_word in zip(ckm_program(vacuum_impedance), fine_words, strict=True):
        crossing = flavor_crossing(
            {SOURCE: result[first], RECEIVER: result[second]}, fine_word, records,
            scale=scale, identity_carriers=identity_carriers, mixing_amplitude=amplitude,
        )
        result[first], result[second] = crossing.amplitudes[SOURCE], crossing.amplitudes[RECEIVER]
        coarse_words.append(crossing.coarse_word)
        outgoing_records.append(crossing.outgoing_record)
        records = crossing.records
    return CKMCrossing(result, tuple(coarse_words), tuple(outgoing_records), records)


def undo_ckm_transfer(
    crossing: CKMCrossing, *, scale: int, identity_carriers: Set[Carrier],
    vacuum_impedance: float = PAPER_VACUUM_IMPEDANCE,
) -> tuple[dict[int, dict[Carrier, complex]], tuple[int, ...], tuple[int, ...]]:
    """Undo the three factors in reverse and recover each original fine word."""
    result = crossing.amplitudes.copy()
    records = crossing.records
    fine_words = []
    steps = zip(reversed(ckm_program(vacuum_impedance)), reversed(crossing.coarse_words),
                reversed(crossing.outgoing_records), strict=True)
    for (first, second, amplitude), coarse, outgoing in steps:
        ports = {SOURCE: result[first], RECEIVER: result[second]}
        restored, word, records = undo_flavor_crossing(
            InterfaceCrossing(ports, coarse, outgoing, records),
            scale=scale, identity_carriers=identity_carriers, mixing_amplitude=amplitude,
        )
        result[first], result[second] = restored[SOURCE], restored[RECEIVER]
        fine_words.append(word)
    return result, tuple(reversed(fine_words)), records
