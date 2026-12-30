"""Verify packet ownership during deterministic clock recovery."""

from __future__ import annotations

from collections import Counter
from itertools import product
from typing import NamedTuple

from pmk_backpressure import Carrier, vacancy_swap
from pmk_cycle import PERIOD
from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import LINES, PORTS
from pmk_listening_recovery import examples, simulate
from pmk_serial_service import default_schedule
from pmk_swap_schedule import COMMIT_PHASE


class Packet(NamedTuple):
    name: str
    payload: bytes
    route: tuple[Direction, ...]


class Attempt(NamedTuple):
    tick: int
    packet: Packet
    source: Carrier
    receiver: Carrier
    outcome: str


class Traffic:
    """One payload carrier per site, with arrivals staged until local commit."""

    def __init__(self, side: int, packets: tuple[Packet, ...]) -> None:
        self.side = side
        self.slots = default_schedule().transfers
        self.registers: dict[Carrier, Packet | None] = {
            Carrier(site, 0): None for site in product(range(side), repeat=3) if sum(site) % 2 == 0
        }
        self.routes = {
            (packet, here): next(port for port in PORTS if neighbor(here, port, side) == there)
            for packet in packets for here, there in zip(packet.route, packet.route[1:])
        }
        for packet in packets:
            source = Carrier(packet.route[0], 0)
            if self.registers[source] is not None:
                raise ValueError('Two packets start in the same carrier.')
            self.registers[source] = packet
        self.expected = Counter(packets)
        self.staged: set[Carrier] = set()
        self.attempts: list[Attempt] = []

    def tick(self, tick: int, phases: dict[Direction, int]) -> None:
        # Determine all grants from the pre-swap state. A node cannot reserve
        # space that would only become available later in this same tick.
        granted = []
        blocked = []
        for source, packet in self.registers.items():
            if packet is None or source in self.staged:
                continue
            outgoing = self.slots.get(phases[source.site])
            if outgoing is None or outgoing != self.routes.get((packet, source.site)):
                continue
            receiver = Carrier(neighbor(source.site, outgoing, self.side), 0)
            if phases[source.site] != phases[receiver.site]:
                outcome = 'phase mismatch'
                blocked.append((source, packet))
            elif self.registers[receiver] is not None:
                outcome = 'receiver full'
                blocked.append((source, packet))
            else:
                outcome = 'picked up'
                granted.append((source, receiver))
            self.attempts.append(Attempt(tick, packet, source, receiver, outcome))

        for source, receiver in granted:
            vacancy_swap(self.registers, source, receiver)
            self.staged.add(receiver)
        if any(self.registers[source] != packet for source, packet in blocked):
            raise ValueError('A failed pickup changed its source register.')
        self.staged = {carrier for carrier in self.staged if phases[carrier.site] != COMMIT_PHASE}
        self.check_inventory()

    def check_inventory(self) -> None:
        actual = Counter(packet for packet in self.registers.values() if packet is not None)
        if actual != self.expected:
            raise ValueError('A packet was lost, duplicated, or changed.')


def verify() -> None:
    origin = (0, 0, 0)
    relay = LINES[0]
    target = neighbor(relay, LINES[1], 4)
    probe = Packet('probe', b'unchanged payload', (origin, relay, target))
    resident = Packet('resident', b'independent payload', (relay, neighbor(relay, LINES[2], 4)))

    for label, faults, packets in (
        ('healthy', {}, (probe,)),
        ('relay one tick ahead', {relay: 1}, (probe,)),
        ('relay one tick behind', {relay: -1}, (probe,)),
        ('sender one tick behind', {origin: -1}, (probe,)),
        ('relay behind and full', {relay: -1}, (probe, resident)),
    ):
        traffic = Traffic(4, packets)
        result = simulate(faults, refreshes=5, on_tick=traffic.tick)
        if not result.agreed or result.phases != ((0, 32),):
            raise ValueError(f'{label} did not regain the original phase.')
        for packet in packets:
            if traffic.registers[Carrier(packet.route[-1], 0)] != packet:
                raise ValueError(f'{packet.name} did not finish its route.')
        hops = [a for a in traffic.attempts if a.packet == probe and a.outcome == 'picked up']
        if (len(hops) != 2 or hops[0].receiver != hops[1].source
                or hops[0].tick // PERIOD >= hops[1].tick // PERIOD):
            raise ValueError(f'{label} violated the committed forwarding boundary.')
        blocked = [a.outcome for a in traffic.attempts if a.packet == probe and a.outcome != 'picked up']
        expected = (['phase mismatch', 'receiver full'] if label == 'relay behind and full'
                    else ['phase mismatch'] if 'behind' in label else [])
        if blocked != expected:
            raise ValueError(f'Unexpected retry history for {label}.')
        print(f'{label}. Blocked attempts {blocked}. Probe pickup ticks {[a.tick for a in hops]}.')

    # A stalled recovery cannot silently discard a packet that is waiting
    # on a link across the phase boundary.
    across_slab = Packet('slab probe', b'held at source', (relay, neighbor(relay, LINES[0], 4)))
    traffic = Traffic(4, (across_slab,))
    result = simulate(examples(4)['two-layer slab'], refreshes=10, on_tick=traffic.tick)
    if (result.agreed or len(traffic.attempts) != 10
            or any(a.outcome != 'phase mismatch' for a in traffic.attempts)
            or traffic.registers[Carrier(relay, 0)] != across_slab):
        raise ValueError('A stalled link failed to hold its packet at the source.')
    print('Unrecovered slab. The packet remained at its source through ten failed attempts.')


if __name__ == '__main__':
    verify()
