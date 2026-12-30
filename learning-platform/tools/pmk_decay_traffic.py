"""Measure local decay-ledger demand from the tagged carrier admission path.

One batch represents a refresh. An occupied source offering a packet counts
as an attempt at each participating endpoint and as a write request at
the destination, even if admission blocks it. Entropic drag requires a
separate account of maintenance work and its cost.
"""

from collections.abc import Iterable
from typing import NamedTuple

from pmk_backpressure import Carrier
from pmk_decay_trigger import EntropicDrag, LocalDecayLedger
from pmk_duplex_schedule import Direction
from pmk_packet_admission import AdmissionResult, TaggedPacket, admit_transfer
from pmk_packet_integrity import Packet


class CarrierOffer(NamedTuple):
    source: Carrier
    destination: Carrier


class DecayTrafficRefresh(NamedTuple):
    ledger: LocalDecayLedger
    admissions: tuple[tuple[CarrierOffer, AdmissionResult], ...]
    focal_attempts: int
    background_attempts: int
    registered_transfers: frozenset[CarrierOffer]


def run_decay_traffic_refresh(
    registers: dict[Carrier, TaggedPacket | None], offers: Iterable[CarrierOffer],
    *, site: Direction, focal_packet: Packet, entropic_drag: EntropicDrag | None = None,
) -> DecayTrafficRefresh:
    """Count occupied offers and write requests, then apply the admission guard."""
    offers = tuple(offers)
    if len({offer.source for offer in offers}) != len(offers):
        raise ValueError('Each source may make at most one offer per refresh.')
    for source, destination in offers:
        if source.site == destination.site:
            raise ValueError('A carrier offer requires two distinct sites.')
        if source not in registers or destination not in registers:
            raise ValueError('Each carrier offer must address existing registers.')

    occupied_offers = tuple((offer, registers[offer.source]) for offer in offers)
    focal_attempts = writes = background_attempts = background_writes = 0
    for (source, destination), tagged in occupied_offers:
        if tagged is None or site not in (source.site, destination.site):
            continue
        incoming = destination.site == site
        if tagged.packet == focal_packet:
            focal_attempts += 1
            writes += incoming
        else:
            background_attempts += 1
            background_writes += incoming

    ledger = LocalDecayLedger(writes, background_writes, entropic_drag)
    # Only sources occupied at the start of the refresh can participate.
    # A packet arriving into a previously empty source waits one refresh.
    admissions = tuple(
        (offer, 'source empty' if tagged is None else admit_transfer(registers, *offer))
        for offer, tagged in occupied_offers
    )
    # TickRegistration keeps distinct typed landings away from the refresh state.
    # For this audit the moved carrier and direction are encoded by the directed
    # offer, and the landing is its destination register. Admission is an atomic
    # vacancy swap. A blocked move leaves the payload at its source, and an
    # empty offer has no payload landing. Count each local transfer once.
    registered_transfers = frozenset(
        offer for offer, status in admissions
        if status == 'admitted' and site in (offer.source.site, offer.destination.site)
    )
    return DecayTrafficRefresh(ledger, admissions, focal_attempts, background_attempts, registered_transfers)
