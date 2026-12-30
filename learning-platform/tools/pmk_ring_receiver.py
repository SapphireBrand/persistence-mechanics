"""RingReceiver microcode with complex amplitudes on the carrier ports.

The request bits and probe use the same classical control as the Lean
receiver. The two port values are live and record carrier doublets here.
Each tick shifts the streams, applies the guarded local reflection and
probe flip, then advances the phase modulo 43.
"""

from dataclasses import dataclass, replace

from pmk_actual_root_repair import actual_root_repair
from pmk_cycle import PERIOD, Requests, exchange_requested, probe_fires
from pmk_walk_reference_protocol import Amplitudes, stream_hop


@dataclass(frozen=True)
class ReceiverSite:
    requests: Requests
    amplitudes: Amplitudes
    probe: bool = False


@dataclass(frozen=True)
class RingReceiverState:
    phase: int
    sites: tuple[ReceiverSite, ...]

    def __post_init__(self) -> None:
        if not 0 <= self.phase < PERIOD:
            raise ValueError('Phase must be in the range 0 through 42.')
        if not self.sites:
            raise ValueError('The ring must have at least one site.')


def _local_step(site: ReceiverSite, amplitudes: Amplitudes, phase: int, either: bool) -> ReceiverSite:
    if exchange_requested(site.requests, either):
        amplitudes = actual_root_repair(amplitudes)
    probe = site.probe ^ probe_fires(site.requests, phase)
    return ReceiverSite(site.requests, amplitudes, probe)


def ring_receiver_tick(state: RingReceiverState, *, either: bool) -> RingReceiverState:
    """Advance the ring by one tick. Select OR with either=True or AND with False."""
    size = len(state.sites)
    arrivals = stream_hop(
        {i: site.amplitudes for i, site in enumerate(state.sites)},
        {i: (i + 1) % size for i in range(size)},
    )
    sites = tuple(_local_step(site, arrivals[i], state.phase, either)
                  for i, site in enumerate(state.sites))
    return RingReceiverState((state.phase + 1) % PERIOD, sites)


def undo_ring_receiver_tick(state: RingReceiverState, *, either: bool) -> RingReceiverState:
    """Rewind the phase, undo the local controls, then reverse the stream hop."""
    size = len(state.sites)
    phase = (state.phase - 1) % PERIOD
    local = tuple(_local_step(site, site.amplitudes, phase, either) for site in state.sites)
    previous = stream_hop(
        {i: site.amplitudes for i, site in enumerate(local)},
        {i: (i - 1) % size for i in range(size)},
    )
    return RingReceiverState(phase, tuple(replace(site, amplitudes=previous[i])
                                          for i, site in enumerate(local)))
