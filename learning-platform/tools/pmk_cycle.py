"""Run the refresh schedule, a reference comparison, or the ring receiver.

Sources in meta-r0ze/physicslib: MaximinRefresh.lean, SubstrateSchedule.lean,
RingReceiver.lean, ClockedRootTrials.lean, and Machine/OpenReferenceFlow.lean.
The schedule and receiver are separate models. A physical link between their
services, ports, and quantum-walk operations is still an input to be derived.
"""

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from typing import NamedTuple, TypeVar


PERIOD = 43
IDLE_COUNT = 11
ADDRESSES_PER_STREAM = 8
IDLE_PHASES = frozenset(PERIOD * k // IDLE_COUNT for k in range(IDLE_COUNT))
PACKETS_PER_REFRESH = 12  # One packet per spatial port in the reference demo.

Stream = tuple[int, int]  # D4 sector, direction address
Requests = tuple[bool, bool]

# Two example bijections with the tied worst wait of four slots. Their
# (worst sector gap, worst direction gap) are (3, 4) and (4, 3).
STREAM_ORDERS: dict[str, tuple[Stream, ...]] = {
    'sector': ((0, 0), (1, 1), (0, 1), (1, 0)),
    'direction': ((0, 0), (1, 1), (1, 0), (0, 1)),
}


class Service(NamedTuple):
    sector: int
    direction: int
    carrier_address: int


def refresh_cycle(stream_order: tuple[Stream, ...]) -> tuple[Service | None, ...]:
    """Return all 43 slots in phase order. None indicates an idle slot."""
    if len(stream_order) != 4 or set(stream_order) != {(0, 0), (0, 1), (1, 0), (1, 1)}:
        raise ValueError('stream_order must contain each sector/direction pair once')
    services = iter(
        Service(sector, direction, address)
        for address in range(ADDRESSES_PER_STREAM)
        for sector, direction in stream_order
    )
    return tuple(None if phase in IDLE_PHASES else next(services) for phase in range(PERIOD))


class ReferenceTick(NamedTuple):
    phase: int
    kind: str
    service: Service | None = None
    packet: int | None = None
    payload: int | None = None
    reference_phase: int | None = None
    phase_difference: int | None = None
    reference_record: int | None = None


def reference_cycle(
    stream_order: tuple[Stream, ...],
    payloads: tuple[int, ...],
    *,
    offsets: tuple[int, int] = (0, 0),
    record: int = 0,
) -> tuple[ReferenceTick, ...]:
    """Read and write one packet per spatial port and compare once in a gap.

    The first two incoming packets supply reference phase words sampled at
    their respective reads. Offsets model a phase error in either word. The
    eight remaining channel service opportunities have no assigned job.
    """
    if len(payloads) != PACKETS_PER_REFRESH:
        raise ValueError(f'expected {PACKETS_PER_REFRESH} packet payloads')
    if not 0 <= record < PERIOD:
        raise ValueError(f'reference record must be in the range 0 through {PERIOD - 1}')
    trace: list[ReferenceTick] = []
    buffer: dict[int, tuple[int, int | None]] = {}
    samples: list[tuple[int, int]] = []
    active_count = 0
    compared = False
    for phase, service in enumerate(refresh_cycle(stream_order)):
        if service is None:
            if len(samples) == 2 and not compared:
                (read_a, phase_a), (read_b, phase_b) = samples
                difference = ((phase_b - read_b) - (phase_a - read_a)) % PERIOD
                # Add the difference into the record while retaining both
                # samples. Subtracting it reverses the comparison.
                record = (record + difference) % PERIOD
                trace.append(ReferenceTick(phase, 'compare', phase_difference=difference,
                                           reference_record=record))
                compared = True
            else:
                trace.append(ReferenceTick(phase, 'idle'))
            continue

        if active_count < PACKETS_PER_REFRESH:
            packet = active_count
            payload = payloads[packet]
            reference_phase = None
            if packet < 2:
                reference_phase = (phase + offsets[packet]) % PERIOD
                samples.append((phase, reference_phase))
            buffer[packet] = payload, reference_phase
            trace.append(ReferenceTick(phase, 'read', service, packet, payload, reference_phase))
        elif active_count < 2 * PACKETS_PER_REFRESH:
            packet = active_count - PACKETS_PER_REFRESH
            payload, reference_phase = buffer.pop(packet)
            trace.append(ReferenceTick(phase, 'write', service, packet, payload, reference_phase))
        else:
            trace.append(ReferenceTick(phase, 'unassigned', service))
        active_count += 1
    return tuple(trace)


@dataclass(frozen=True)
class Site:
    requests: Requests
    live: bool
    record: bool
    probe: bool = False  # Which of the two reflection-orbit labels is held


@dataclass(frozen=True)
class RingState:
    phase: int
    sites: tuple[Site, ...]

    def __post_init__(self) -> None:
        if not 0 <= self.phase < PERIOD:
            raise ValueError('phase must be in the range 0 through 42')
        if not self.sites:
            raise ValueError('the ring must have at least one site')


def exchange_requested(requests: Requests, either: bool) -> bool:
    """Use the OR guard when either is true, and the AND guard otherwise."""
    return any(requests) if either else all(requests)


Payload = TypeVar('Payload')


def exchange_ports(ports: tuple[Payload, Payload]) -> tuple[Payload, Payload]:
    """Exchange the complete payloads on a pair of ports."""
    first, second = ports
    return second, first


def scatter(live: bool, record: bool, requests: Requests, either: bool) -> tuple[bool, bool]:
    ports = live, record
    return exchange_ports(ports) if exchange_requested(requests, either) else ports


def probe_fires(requests: Requests, phase: int) -> bool:
    return phase < 2 and requests[phase]


def ring_tick(state: RingState, *, either: bool) -> RingState:
    """Perform one `RingReceiver.tick`. Select OR with either=True or AND with False."""
    sites = state.sites
    size = len(sites)
    updated = []
    for index, site in enumerate(sites):
        live, record = scatter(
            sites[(index - 1) % size].live,
            sites[(index + 1) % size].record,
            site.requests,
            either,
        )
        updated.append(Site(site.requests, live, record, site.probe ^ probe_fires(site.requests, state.phase)))
    return RingState((state.phase + 1) % PERIOD, tuple(updated))


def undo_ring_tick(state: RingState, *, either: bool) -> RingState:
    """Rewind the phase, undo the local involutions, and reverse the shifts."""
    phase = (state.phase - 1) % PERIOD
    arrivals = tuple(scatter(site.live, site.record, site.requests, either) for site in state.sites)
    size = len(arrivals)
    return RingState(phase, tuple(
        Site(site.requests, arrivals[(index + 1) % size][0], arrivals[(index - 1) % size][1],
             site.probe ^ probe_fires(site.requests, phase))
        for index, site in enumerate(state.sites)
    ))


def receiver_cycle(initial: RingState, *, either: bool) -> tuple[RingState, ...]:
    """Return the initial state and the states after each of 43 ticks."""
    history = [initial]
    for _ in range(PERIOD):
        history.append(ring_tick(history[-1], either=either))
    return tuple(history)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    refresh = commands.add_parser('refresh', help='print the 43-slot service schedule as CSV')
    refresh.add_argument('--order', choices=STREAM_ORDERS, required=True)
    reference = commands.add_parser('reference', help='compare two clock references during a refresh')
    reference.add_argument('--order', choices=STREAM_ORDERS, default='sector')
    reference.add_argument('--offset-a', type=int, default=0, help='phase offset of the first reference')
    reference.add_argument('--offset-b', type=int, default=0, help='phase offset of the second reference')
    receiver = commands.add_parser('receiver', help='print a three-site receiver trace as CSV')
    receiver.add_argument('--guard', choices=('and', 'or'), required=True)
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, lineterminator='\n')
    if args.command == 'refresh':
        writer.writerow(('phase', 'kind', 'sector', 'direction', 'carrier_address'))
        for phase, service in enumerate(refresh_cycle(STREAM_ORDERS[args.order])):
            writer.writerow((phase, 'service', *service) if service is not None else (phase, 'idle', '', '', ''))
    elif args.command == 'reference':
        trace = reference_cycle(STREAM_ORDERS[args.order], tuple(range(PACKETS_PER_REFRESH)),
                                offsets=(args.offset_a, args.offset_b))
        writer.writerow(('phase', 'next_phase', 'kind', 'sector', 'direction', 'carrier_address',
                         'packet', 'payload', 'reference_phase', 'phase_difference', 'reference_record'))
        for tick in trace:
            service = tick.service or ('', '', '')
            writer.writerow((tick.phase, (tick.phase + 1) % PERIOD, tick.kind, *service,
                             tick.packet, tick.payload, tick.reference_phase,
                             tick.phase_difference, tick.reference_record))
    else:
        # Demo inputs with zero, one and two requests, so the AND and OR runs differ.
        initial = RingState(0, (
            Site((False, False), True, False),
            Site((True, False), False, False),
            Site((True, True), False, True),
        ))
        writer.writerow(('ticks_elapsed', 'phase', 'site', 'request_0', 'request_1', 'live', 'record', 'probe'))
        for ticks, state in enumerate(receiver_cycle(initial, either=args.guard == 'or')):
            for index, site in enumerate(state.sites):
                writer.writerow((ticks, state.phase, index, *map(int, (*site.requests, site.live, site.record, site.probe))))


if __name__ == '__main__':
    main()
