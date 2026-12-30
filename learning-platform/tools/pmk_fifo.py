"""Compare local clock progress and packet latency under two loads.

Each reference tick advances the clock and services at most one FIFO job.
Each admitted packet queues a port read, which queues its port write.
With --queue-clock, the clock advances through a circulating FIFO job instead.
"""

from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass

from pmk_cycle import PERIOD


@dataclass(frozen=True)
class PortRead:
    arrival_tick: int


@dataclass(frozen=True)
class PortWrite:
    arrival_tick: int


@dataclass(frozen=True)
class Result:
    clock_advances: int
    offered: int
    refused: int
    completed: int
    pending: int
    total_delay: int
    max_delay: int

    @property
    def clock_cycles(self) -> int:
        return self.clock_advances // PERIOD

    @property
    def clock_phase(self) -> int:
        return self.clock_advances % PERIOD

    @property
    def mean_delay(self) -> float | None:
        return self.total_delay / self.completed if self.completed else None


def simulate(
    ticks: int, arrival_every: int, packet_capacity: int, *, queue_clock: bool = False
) -> Result:
    """Measure delays from arrival at tick start to write completion at tick end."""
    if min(ticks, arrival_every, packet_capacity) < 1:
        raise ValueError("ticks, arrival interval, and packet capacity must be positive")

    # None is the one circulating clock job. Capacity counts packets only.
    queue: deque[PortRead | PortWrite | None] = deque()
    clock_jobs = int(queue_clock)
    if queue_clock:
        queue.append(None)
    clock_advances = offered = refused = completed = total_delay = max_delay = 0

    for tick in range(ticks):
        if not queue_clock:
            clock_advances += 1
        if tick % arrival_every == 0:
            offered += 1
            if len(queue) - clock_jobs < packet_capacity:
                queue.append(PortRead(tick))
            else:
                refused += 1

        if not queue:
            continue
        job = queue.popleft()
        if job is None:
            clock_advances += 1
            queue.append(None)
        elif isinstance(job, PortRead):
            queue.append(PortWrite(job.arrival_tick))
        else:
            completed += 1
            delay = tick + 1 - job.arrival_tick
            total_delay += delay
            max_delay = max(max_delay, delay)

    return Result(clock_advances, offered, refused, completed, len(queue) - clock_jobs,
                  total_delay, max_delay)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ticks", type=int, default=30 * PERIOD)
    parser.add_argument("--light-every", type=int, default=30, help="light arrival interval")
    parser.add_argument("--heavy-every", type=int, default=3, help="heavy arrival interval")
    parser.add_argument("--capacity", type=int, default=12, help="packet capacity per node")
    parser.add_argument("--queue-clock", action="store_true",
                        help="make clock advances compete with port jobs in the FIFO")
    args = parser.parse_args()

    try:
        light = simulate(args.ticks, args.light_every, args.capacity, queue_clock=args.queue_clock)
        heavy = simulate(args.ticks, args.heavy_every, args.capacity, queue_clock=args.queue_clock)
    except ValueError as error:
        parser.error(str(error))

    clock_mode = "clock advances queued" if args.queue_clock else "clock advances every tick"
    print(f"{args.ticks} reference ticks, {args.capacity} packet places per node, {clock_mode}")
    print(f"{'Load':<7} {'Arrival interval':>16} {'Offered':>8} {'Completed':>10}"
          f" {'Pending':>7} {'Refused':>7} {'Mean delay':>11} {'Max delay':>10}"
          f" {'Clock steps':>11} {'Cycles':>7} {'Phase':>6}")
    for name, interval, result in (
        ("Light", args.light_every, light),
        ("Heavy", args.heavy_every, heavy),
    ):
        mean = f"{result.mean_delay:.3f}" if result.mean_delay is not None else "-"
        maximum = str(result.max_delay) if result.completed else "-"
        print(f"{name:<7} {interval:>16} {result.offered:>8} {result.completed:>10}"
              f" {result.pending:>7} {result.refused:>7} {mean:>11} {maximum:>10}"
              f" {result.clock_advances:>11} {result.clock_cycles:>7} {result.clock_phase:>6}")


if __name__ == "__main__":
    main()
