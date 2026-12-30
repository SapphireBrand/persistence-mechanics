"""RecordTransport.lean as a reversible FIFO with one boundary port.

The buffer is ordered from oldest to newest. The caller supplies one
incoming record and retains the outgoing record and the updated buffer.
The shift moves each whole record and preserves its amplitudes and labels.
"""

from collections.abc import Iterable
from typing import TypeVar

from pmk_walk_reference_protocol import shift_stream


Record = TypeVar('Record')


def _shift_ports(
    boundary: Record, buffer: tuple[Record, ...], offset: int,
) -> tuple[Record, tuple[Record, ...]]:
    ports = dict(enumerate((boundary, *buffer)))
    size = len(ports)
    shifted = shift_stream(ports, {i: (i + offset) % size for i in ports})
    return shifted[0], tuple(shifted[i] for i in range(1, size))


def record_transport_tick(
    incoming: Record, buffer: tuple[Record, ...],
) -> tuple[Record, tuple[Record, ...]]:
    """Return the oldest record and append the incoming record at the tail."""
    return _shift_ports(incoming, buffer, -1)


def undo_record_transport_tick(
    outgoing: Record, buffer: tuple[Record, ...],
) -> tuple[Record, tuple[Record, ...]]:
    """Recover the original incoming record and buffer by reversing the shift."""
    return _shift_ports(outgoing, buffer, 1)


def record_transport(
    inputs: Iterable[Record], buffer: tuple[Record, ...],
) -> tuple[tuple[Record, ...], tuple[Record, ...]]:
    """Return the complete output stream and final buffer, both in FIFO order."""
    outputs = []
    for incoming in inputs:
        outgoing, buffer = record_transport_tick(incoming, buffer)
        outputs.append(outgoing)
    return tuple(outputs), buffer
