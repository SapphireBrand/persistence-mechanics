"""Exercise persistent per-link rendezvous on fixed phase-offset slabs."""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass
from itertools import product
from typing import NamedTuple

from pmk_cycle import PERIOD
from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import LINES
from pmk_packet_integrity import Packet
from pmk_plaquette import Comparison
from pmk_serial_service import Schedule, default_schedule
from pmk_swap_schedule import COMMIT_PHASE


SIDE = 4
SLAB_STEPS = ((1, 1, 0), (0, 1, 1), (1, 0, 1))


@dataclass
class Port:
    offer: tuple[int, Packet] | None = None
    request: int | None = None


class Pickup(NamedTuple):
    packet: Packet
    offered: int
    requested: int
    clocks: Comparison


class RouteTraffic:
    """One FIFO route with one outstanding request and offer per link.

    Endpoints post only on the booked direction's slot. A request reserves
    space until pickup. By default, both markers survive local tick 42.
    The exact-tick benchmark expires unmatched markers at each tick's end.
    """

    def __init__(
        self, route: tuple[Direction, ...], packet_count: int, *, persistent: bool = True,
        schedule: Schedule | None = None,
    ) -> None:
        if schedule is None:
            schedule = default_schedule()
        self.persistent = persistent
        self.slots = [next(phase for phase, direction in schedule.transfers.items()
                           if neighbor(source, direction, SIDE) == target)
                      for source, target in zip(route, route[1:])]
        self.event_phases = tuple(frozenset((COMMIT_PHASE, *self.slots[max(0, site - 1):site + 1]))
                                  for site in range(len(route)))
        self.ports = [Port() for _ in self.slots]
        self.pickups: list[list[Pickup]] = [[] for _ in self.slots]
        self.committed: list[deque[Packet]] = [deque() for _ in route]
        self.staged: list[deque[Packet]] = [deque() for _ in route]
        self.capacity = [packet_count, *([1] * (len(route) - 2)), packet_count]
        self.inventory: Counter[Packet] = Counter()
        self.commit_times: dict[tuple[int, Packet], int] = {}
        self.released: list[Packet] = []

    def release(self, packet: Packet) -> None:
        self.committed[0].append(packet)
        self.inventory[packet] += 1
        self.released.append(packet)

    def tick(self, tick: int, phases: tuple[int, ...], *, held: frozenset[int] = frozenset()) -> None:
        # Paired markers are consumed on the tick that posts the second one.
        # Without a new marker or commit, the queues and ports cannot change.
        if not any(phase in active for phase, active in zip(phases, self.event_phases, strict=True)):
            return
        for site, phase in enumerate(phases):
            if site not in held and phase == COMMIT_PHASE:
                self.commit_times.update(((site, packet), tick) for packet in self.staged[site])
                self.committed[site].extend(self.staged[site])
                self.staged[site].clear()

        # Book from a common snapshot so one pickup cannot create an
        # outgoing offer or free a reserved vacancy in the same tick.
        for link, (port, phase) in enumerate(zip(self.ports, self.slots, strict=True)):
            target = link + 1
            if (link not in held and port.offer is None and phases[link] == phase
                    and self.committed[link]):
                port.offer = (tick, self.committed[link][0])
            if (target not in held and port.request is None and phases[target] == phase
                    and len(self.staged[target]) + len(self.committed[target]) < self.capacity[target]):
                port.request = tick

        for link, port in enumerate(self.ports):
            if port.offer is None or port.request is None:
                if not self.persistent:
                    self.ports[link] = Port()
                continue
            target = link + 1
            offered, packet = port.offer
            if len(self.committed[target]) + len(self.staged[target]) >= self.capacity[target]:
                raise ValueError('A pickup would exceed the reserved receiver capacity.')
            if self.committed[link].popleft() != packet:
                raise ValueError('A pickup did not remove the offered queue head.')
            self.staged[target].append(packet)
            self.pickups[link].append(Pickup(packet, offered, port.request,
                                             Comparison(tick, phases[link], phases[target])))
            self.ports[link] = Port()

        if Counter(packet for queue in self.committed + self.staged for packet in queue) != self.inventory:
            raise ValueError('A packet was lost, duplicated, or changed.')
        if list(self.committed[-1]) != self.released[:len(self.committed[-1])]:
            raise ValueError('The destination received out of FIFO order.')


def simulate(
    route: tuple[Direction, ...], offsets: tuple[int, ...], packets: tuple[Packet, ...],
) -> tuple[list[list[Pickup]], dict[tuple[int, Packet], int]]:
    traffic = RouteTraffic(route, len(packets))
    for packet in packets:
        traffic.release(packet)
    ticks = PERIOD * (len(route) + 1) * (len(packets) + 1)
    for tick in range(ticks):
        traffic.tick(tick, tuple((tick + offset) % PERIOD for offset in offsets))
        if len(traffic.committed[-1]) == len(packets):
            return traffic.pickups, traffic.commit_times
    raise ValueError('The routed packets did not reach the destination.')


def cases() -> None:
    offer_crossings = request_crossings = 0
    stale_zeroes = 0
    for axis, step in enumerate(SLAB_STEPS):
        for magnitude in (1, 21):
            waits = []
            first_waits = []
            for sign, outward in product((-1, 1), (False, True)):
                inside, outside = step, neighbor(step, step, SIDE)
                source, relay = (inside, outside) if outward else (outside, inside)
                route = (source, relay, neighbor(relay, LINES[5], SIDE))
                offsets = tuple(sign * magnitude if site[axis] < 2 else 0 for site in route)
                packets = tuple(Packet(str(i), bytes((i, 123, 255 - i)), route) for i in range(4))
                pickups, commits = simulate(route, offsets, packets)
                for link, exchanges in enumerate(pickups):
                    if tuple(exchange.packet for exchange in exchanges) != packets:
                        raise ValueError('A link did not preserve FIFO.')
                    for exchange in exchanges:
                        if exchange.clocks.difference != offsets[link + 1] - offsets[link]:
                            raise ValueError('The live latch measured the wrong signed phase difference.')
                        offer_phase = (exchange.offered + offsets[link]) % PERIOD
                        if exchange.clocks.difference and exchange.clocks.phase_b == offer_phase:
                            stale_zeroes += 1
                        if link:
                            previous = next(p for p in pickups[link - 1] if p.packet == exchange.packet)
                            if not previous.clocks.tick < commits[link, exchange.packet] < exchange.clocks.tick:
                                raise ValueError('A received packet forwarded before its local commit.')
                        # The next local commit after posting may precede
                        # pickup. Neither marker should expire at that edge.
                        offer_commit = exchange.offered + (COMMIT_PHASE - exchange.offered - offsets[link]) % PERIOD
                        request_commit = exchange.requested + (COMMIT_PHASE - exchange.requested - offsets[link + 1]) % PERIOD
                        offer_crossings += offer_commit <= exchange.clocks.tick
                        request_crossings += request_commit <= exchange.clocks.tick
                waits.extend(exchange.clocks.tick - min(exchange.offered, exchange.requested)
                             for exchange in pickups[0])
                first_waits.append(pickups[0][0].clocks.tick
                                   - min(pickups[0][0].offered, pickups[0][0].requested))
            print(f'{"xyz"[axis]}, {magnitude}-tick slab: FIFO and signed latch passed; '
                  f'first packet waited {min(first_waits)} to {max(first_waits)} ticks, '
                  f'queued traffic {min(waits)} to {max(waits)} ticks.')
    if not offer_crossings or not request_crossings or not stale_zeroes:
        raise ValueError('The cases did not exercise commit persistence and stale phase readings.')
    print(f'{offer_crossings} offers and {request_crossings} requests survived a local commit. '
          'Packet inventory remained exact on every tick.')
    print(f'Using the phase at offer time would have hidden {stale_zeroes} real mismatches.')


if __name__ == '__main__':
    cases()
