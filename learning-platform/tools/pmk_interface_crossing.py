"""Standalone reversible interface crossing inspired by Paper III, II.B–C.

The prototype translates a signed integer word from fine to coarse units.
For a supplied integer scale, divmod separates the translated quotient
from the mismatch. The mismatch travels through the record FIFO. Its
outgoing word is retained, so an occupied FIFO can also be restored.
"""

from collections.abc import Mapping
from operator import index
from typing import NamedTuple

from pmk_actual_root_repair import Carrier
from pmk_record_transport import record_transport_tick, undo_record_transport_tick
from pmk_two_site_handoff import two_site_handoff, undo_two_site_handoff
from pmk_walk_reference_protocol import Amplitudes


class InterfaceCrossing(NamedTuple):
    amplitudes: dict[int, dict[Carrier, complex]]
    coarse_word: int
    outgoing_record: int
    records: tuple[int, ...]


def interface_crossing(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, scale: int, exchange: bool,
) -> InterfaceCrossing:
    """Hand off the amplitudes and translate the word while exporting the FIFO exit."""
    scale = index(scale)
    if scale <= 0:
        raise ValueError('The interface scale must be a positive integer.')
    coarse_word, remainder = divmod(index(fine_word), scale)
    arrived = two_site_handoff(amplitudes, exchange=exchange)
    outgoing, updated = record_transport_tick(remainder, records)
    return InterfaceCrossing(arrived, coarse_word, outgoing, updated)


def undo_interface_crossing(
    crossing: InterfaceCrossing, *, scale: int, exchange: bool,
) -> tuple[dict[int, dict[Carrier, complex]], int, tuple[int, ...]]:
    """Recover the input amplitudes, fine word, and previous FIFO exactly."""
    scale = index(scale)
    if scale <= 0:
        raise ValueError('The interface scale must be a positive integer.')
    remainder, records = undo_record_transport_tick(crossing.outgoing_record, crossing.records)
    remainder = index(remainder)
    if not 0 <= remainder < scale:
        raise ValueError('The recovered mismatch lies outside the interface scale.')
    fine_word = scale * index(crossing.coarse_word) + remainder
    amplitudes = undo_two_site_handoff(crossing.amplitudes, exchange=exchange)
    return amplitudes, fine_word, records
