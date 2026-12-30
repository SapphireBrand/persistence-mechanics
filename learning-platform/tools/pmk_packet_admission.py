"""Standalone source-held admission using Paper V's exclusion key (IV.A).

Physical channels use local IDs 0 through 15. The caller supplies exact,
canonical synchronization-offset labels in a common frame for comparison.
Register addresses and exclusion keys are distinct. The caller supplies
the offered register and the order of admission attempts.
"""

from dataclasses import dataclass
from typing import Literal, NamedTuple

from pmk_backpressure import Carrier, vacancy_swap
from pmk_packet_integrity import Packet


ACTIVE_CHANNELS = 16
AdmissionResult = Literal['admitted', 'source empty', 'key occupied', 'destination occupied']


@dataclass(frozen=True)
class OccupancyKey:
    channel: int
    synchronization_offset: int

    def __post_init__(self) -> None:
        if not isinstance(self.channel, int) or not 0 <= self.channel < ACTIVE_CHANNELS:
            raise ValueError('The channel must be an integer from 0 through 15.')
        if not isinstance(self.synchronization_offset, int):
            raise ValueError('The synchronization offset must be a canonical integer label.')


class TaggedPacket(NamedTuple):
    packet: Packet
    key: OccupancyKey


def admit_transfer(
    registers: dict[Carrier, TaggedPacket | None], source: Carrier, destination: Carrier,
) -> AdmissionResult:
    """Guard a vacancy swap by the destination site's occupied channel/offset pairs.

    All resident packets at the destination participate in the check.
    A failed attempt leaves both nodes' registers untouched.
    """
    if source.site == destination.site:
        raise ValueError('An admission transfer requires two distinct sites.')
    incoming, slot = registers[source], registers[destination]
    if incoming is None:
        return 'source empty'
    if any(carrier.site == destination.site and resident is not None and resident.key == incoming.key
           for carrier, resident in registers.items()):
        return 'key occupied'
    if slot is not None:
        return 'destination occupied'

    vacancy_swap(registers, source, destination)
    return 'admitted'
