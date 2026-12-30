"""Run seeded clock recovery trials with payload checks on every tick."""

from __future__ import annotations

import argparse
from collections import Counter

from pmk_backpressure import Carrier
from pmk_cycle import PERIOD
from pmk_duplex_schedule import Direction, neighbor
from pmk_link_schedule import LINES
from pmk_listening_recovery import Result, examples, simulate
from pmk_packet_integrity import Packet, Traffic


def run_case(
    faults: dict[Direction, int], side: int, refreshes: int, seed: int,
    *, listen_any_neighbor: bool = False,
) -> tuple[Result, Counter[str]]:
    relay = LINES[0]
    # Start with the relay occupied by another packet. The probe must wait
    # for a vacancy before its first hop and a local commit before its second.
    packets = (
        Packet('probe', bytes(range(256)), ((0, 0, 0), relay, neighbor(relay, LINES[1], side))),
        Packet('resident', b'independent payload', (relay, neighbor(relay, LINES[2], side))),
    )
    traffic = Traffic(side, packets)
    result = simulate(faults, side, refreshes, seed=seed, on_tick=traffic.tick,
                      listen_any_neighbor=listen_any_neighbor)
    if result.agreed:
        offset, _ = result.phases[0]
        # Equal phases are absorbing under the cosine rule. Allow staged
        # packets to finish their routes after the phase experiment ends.
        sites = tuple(carrier.site for carrier in traffic.registers)
        for tick in range(result.elapsed, result.elapsed + 4 * PERIOD):
            traffic.tick(tick, dict.fromkeys(sites, (tick + offset) % PERIOD))
        if any(traffic.registers[Carrier(packet.route[-1], 0)] != packet for packet in packets):
            raise ValueError('A packet failed to finish its route after synchronization.')
    traffic.check_inventory()
    return result, Counter(attempt.outcome for attempt in traffic.attempts)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--side', type=int, default=4)
    parser.add_argument('--refreshes', type=int, default=10000)
    parser.add_argument('--seeds', type=int, nargs='+', default=(0, 1, 2, 3, 4))
    parser.add_argument('--case', action='append', help='Exact name of a deterministic fault example.')
    parser.add_argument('--listen-any-neighbor', action='store_true',
                        help='Choose uniformly from all 12 neighbors after a miss.')
    args = parser.parse_args()
    if args.side < 4 or args.side % 2 or args.refreshes < 1:
        parser.error('Choose an even side of at least four and a positive duration.')
    cases = examples(args.side)
    for name in args.case or cases:
        if name not in cases:
            parser.error(f'Unknown fault case {name!r}.')
        for seed in args.seeds:
            result, attempts = run_case(cases[name], args.side, args.refreshes, seed,
                                        listen_any_neighbor=args.listen_any_neighbor)
            status = 'agreed' if result.agreed else 'time limit'
            print(f'{name}, seed {seed}: {status} at tick {result.elapsed}; '
                  f'phases {dict(result.phases)}; packet integrity OK; '
                  f'blocked by phase {attempts["phase mismatch"]}, capacity {attempts["receiver full"]}',
                  flush=True)


if __name__ == '__main__':
    main()
