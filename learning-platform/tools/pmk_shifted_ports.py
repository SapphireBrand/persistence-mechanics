"""Test the existing one-tick rendezvous policy with independently shifted ports."""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass, field
from itertools import product
from typing import NamedTuple

from pmk_cycle import PERIOD
from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import opposite
from pmk_plaquette import PhaseWord
from pmk_serial_service import default_schedule
from pmk_swap_repair import phase_corrections
from pmk_swap_schedule import COMMIT_PHASE


class LinkBits(NamedTuple):
    received: bool
    picked_up: bool


@dataclass
class PhaseProbe:
    shift: int = 0
    observations: list[LinkBits] = field(default_factory=list)

    def decide(self, expected: int) -> int:
        """Try adjacent slots only after a full window establishes loss of contact."""
        observations, self.observations = self.observations, []
        if len(observations) != expected:
            return 0
        if not self.shift:
            if not any(bits.received or bits.picked_up for bits in observations):
                self.shift = -1
            return 0
        if all(bits.received and bits.picked_up for bits in observations):
            correction, self.shift = self.shift, 0
            return correction
        self.shift = 1 if self.shift == -1 else -1
        return 0


class Frame(NamedTuple):
    payloads: int
    timestamps: int
    relay_payloads: tuple[int, int]
    relay_timestamps: tuple[int, int]
    ready_checks: int
    skipped_checks: int
    repairs: int
    offset_after: int
    reacquisitions: int = 0
    relay_observations: tuple[LinkBits, ...] = ()


def simulate(
    offset: int, refreshes: int, side: int = 4, relay: Direction = (0, 0, 0),
    *, search: bool = False,
) -> tuple[Frame, ...]:
    """Count deliveries and repair attempts while both ends follow local clocks.

    An exchange needs the sender and receiver to be in the same directed
    service at the same instant. Each check uses four fresh timestamps and
    requires the last to have arrived on the preceding tick. Payloads are
    fixed test words, so missing-input behavior at commit stays out of scope.

    The two-bit search assumes the sender can observe a successful pickup
    locally, as when a successful swap consumes a marker in its send register.
    It does not send a second network message to acknowledge the swap.
    """
    if offset not in (-1, 0, 1) or refreshes < 1 or side < 4 or side % 2:
        raise ValueError('Use a one-tick lead or lag, positive duration, and an even side of at least four.')
    schedule = default_schedule()
    timestamp_slots = schedule.timestamps
    if timestamp_slots is None:
        raise ValueError('The shifted-port test needs separate timestamp services.')
    words = {site: i for i, site in enumerate(
        site for site in product(range(side), repeat=3) if sum(site) % 2 == 0
    )}
    if relay not in words:
        raise ValueError('The injected relay must be a site in the periodic lattice.')
    errors = dict.fromkeys(words, 0)
    errors[relay] = offset
    samples: dict[Direction, list[PhaseWord]] = {site: [] for site in words}
    probes = {site: PhaseProbe() for site in words} if search else {}
    frames = []
    for refresh in range(refreshes):
        arrivals: dict[tuple[Direction, Direction], int] = {}
        delivered = Counter()
        relay_sent = Counter()
        relay_received = Counter()
        ready = skipped = repaired = acquired = 0
        relay_observations = []
        for tick in range(refresh * PERIOD, (refresh + 1) * PERIOD):
            phases = {site: (tick + error) % PERIOD for site, error in errors.items()}
            stamp_phases = ({site: (phase + probes[site].shift) % PERIOD for site, phase in phases.items()}
                            if search else phases)
            sent_stamps: set[Direction] = set()
            received_stamps: set[Direction] = set()
            for kind, slots, port_phases in (('payload', schedule.transfers, phases),
                                             ('timestamp', timestamp_slots, stamp_phases)):
                for sender, phase in port_phases.items():
                    direction = slots.get(phase)
                    if direction is None:
                        continue
                    receiver = neighbor(sender, direction, side)
                    if port_phases[receiver] != phase:
                        continue
                    delivered[kind] += 1
                    if sender == relay:
                        relay_sent[kind] += 1
                    if receiver == relay:
                        relay_received[kind] += 1
                    if kind == 'payload':
                        arrivals[receiver, opposite(direction)] = words[sender]
                    else:
                        sent_stamps.add(sender)
                        received_stamps.add(receiver)
                        # A search probe counts as a rendezvous, but other
                        # clocks do not use its shifted phase for a vote.
                        if not search or not (probes[sender].shift or probes[receiver].shift):
                            samples[receiver].append(PhaseWord(tick, phase))

            if search:
                for site, phase in stamp_phases.items():
                    if phase in timestamp_slots:
                        bits = LinkBits(site in received_stamps, site in sent_stamps)
                        probes[site].observations.append(bits)
                        if site == relay:
                            relay_observations.append(bits)

            eligible = {}
            for site, phase in phases.items():
                if phase not in schedule.checks:
                    continue
                stamps = samples[site]
                if len(stamps) == 4 and stamps[-1].tick == tick - 1:
                    ready += 1
                    eligible[site] = stamps
                else:
                    skipped += 1
                samples[site] = []
            for correction in phase_corrections(eligible, errors, tick):
                errors[correction.relay] += correction.adjustment
                repaired += 1
            for site, probe in probes.items():
                if phases[site] == COMMIT_PHASE:
                    adjustment = probe.decide(len(timestamp_slots))
                    if adjustment:
                        errors[site] += adjustment
                        acquired += 1

        if len(arrivals) != delivered['payload']:
            raise ValueError('A payload unexpectedly overwrote another arrival.')
        frames.append(Frame(
            len(arrivals), delivered['timestamp'],
            (relay_sent['payload'], relay_received['payload']),
            (relay_sent['timestamp'], relay_received['timestamp']),
            ready, skipped, repaired, errors[relay], acquired, tuple(relay_observations),
        ))
    return tuple(frames)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refreshes', type=int, default=10)
    parser.add_argument('--search', action='store_true', help='Try adjacent phases on total timestamp loss.')
    args = parser.parse_args()
    if args.refreshes < 1:
        parser.error('Choose at least one refresh.')
    for offset in (0, 1, -1):
        frames = simulate(offset, args.refreshes, search=args.search)
        first = frames[0]
        print(f'Initial offset {offset:+}: {first.payloads} payloads and {first.timestamps} timestamps '
              f'delivered in first refresh.')
        print(f'  Relay sent/received {first.relay_payloads} payloads and '
              f'{first.relay_timestamps} timestamps.')
        print(f'  First refresh: {first.ready_checks} checks ran, {first.skipped_checks} lacked readings.')
        print(f'  Total repairs {sum(frame.repairs for frame in frames)}, '
              f'offset after {args.refreshes} refreshes {frames[-1].offset_after:+}.')
        if args.search:
            for i, frame in enumerate(frames, start=1):
                if frame.reacquisitions:
                    print(f'  Reacquired contact in refresh {i}, offset now {frame.offset_after:+}.')
            counts = Counter((int(bits.received), int(bits.picked_up)) for bits in first.relay_observations)
            print(f'  First-refresh (received, picked up) counts {dict(counts)}.')


if __name__ == '__main__':
    main()
