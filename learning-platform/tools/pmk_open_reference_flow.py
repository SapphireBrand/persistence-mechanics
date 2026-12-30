"""OpenReferenceFlow.lean on a finite window of the integer line.

Live amplitudes travel right and record amplitudes travel left. The
boundary ports are explicit inputs and outputs of each step. The caller
supplies the incoming reference stream and retains the outgoing records.
"""

from collections.abc import Mapping
from typing import NamedTuple

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS, actual_root_repair, root_reference_preparation
from pmk_walk_reference_protocol import Amplitudes, stream_hop


class BoundaryStreams(NamedTuple):
    """Live enters from the left and exits right. Record goes the other way."""

    live: Amplitudes
    record: Amplitudes


Window = tuple[Amplitudes, ...]


class ReferenceRenewal(NamedTuple):
    seed: Amplitudes
    receiver: Amplitudes
    incoming_live: Amplitudes | None = None


class RenewedReference(NamedTuple):
    receiver: Amplitudes
    outgoing: BoundaryStreams


def renew_reference(request: ReferenceRenewal) -> RenewedReference:
    """Load one exact reference at a single open receiver, retaining both exits."""
    (receiver,), outgoing = open_reference_flow_tick((request.receiver,), _renewal_input(request), coupling_site=0)
    return RenewedReference(receiver, outgoing)


def _renewal_input(request: ReferenceRenewal) -> BoundaryStreams:
    seed = {carrier: amplitude for carrier, amplitude in request.seed.items() if amplitude != 0}
    if seed != {LIVE_CARRIERS[0]: 1}:
        raise ValueError('Reference renewal needs the supplied unit positive-live seed.')
    return BoundaryStreams(request.incoming_live or {}, root_reference_preparation(seed))


def shared_reference_renewal(requests: Mapping[int, ReferenceRenewal]) -> dict[int, RenewedReference]:
    """Renew disjoint tagged receivers in one stream hop, with one supplied seed per receiver."""
    field = {(address, 0): request.receiver for address, request in requests.items()}
    field.update({(address, 1): _boundary_amplitudes(_renewal_input(request)) for address, request in requests.items()})
    shifted = stream_hop(field, {(address, port): (address, 1 - port) for address, port in field})
    return {address: RenewedReference(actual_root_repair(shifted[address, 0]), _boundary_streams(shifted[address, 1]))
            for address in requests}


def _boundary_amplitudes(boundary: BoundaryStreams) -> Amplitudes:
    if not (boundary.live.keys() <= set(LIVE_CARRIERS) and boundary.record.keys() <= set(RECORD_CARRIERS)):
        raise ValueError('Each boundary stream accepts only its own carrier doublet.')
    return {**boundary.live, **boundary.record}


def _boundary_streams(amplitudes: Amplitudes) -> BoundaryStreams:
    return BoundaryStreams(
        {carrier: amplitude for carrier, amplitude in amplitudes.items() if carrier in LIVE_CARRIERS},
        {carrier: amplitude for carrier, amplitude in amplitudes.items() if carrier in RECORD_CARRIERS},
    )


def _shift_window(
    state: Window, boundary: BoundaryStreams, direction: int,
) -> tuple[Window, BoundaryStreams]:
    # One temporary position holds the two boundary inputs. After the
    # hop its arrivals are returned to the caller as the boundary outputs.
    # Nothing from that position feeds the next tick automatically.
    edge = len(state)
    field = dict(enumerate((*state, _boundary_amplitudes(boundary))))
    route = {site: (site + direction) % len(field) for site in field}
    shifted = stream_hop(field, route)
    return tuple(shifted[site] for site in range(edge)), _boundary_streams(shifted[edge])


def open_reference_flow_tick(
    state: Window, incoming: BoundaryStreams, *, coupling_site: int,
) -> tuple[Window, BoundaryStreams]:
    """Shift both streams, exchange at the coupling site, and return both exits."""
    if not 0 <= coupling_site < len(state):
        raise ValueError('The coupling site must belong to the line window.')
    shifted, outgoing = _shift_window(state, incoming, 1)
    coupled = actual_root_repair(shifted[coupling_site])
    return (*shifted[:coupling_site], coupled, *shifted[coupling_site + 1:]), outgoing


def undo_open_reference_flow_tick(
    state: Window, outgoing: BoundaryStreams, *, coupling_site: int,
) -> tuple[Window, BoundaryStreams]:
    """Recover the previous window and boundary inputs from both exits."""
    if not 0 <= coupling_site < len(state):
        raise ValueError('The coupling site must belong to the line window.')
    uncoupled = actual_root_repair(state[coupling_site])
    before_coupling = (*state[:coupling_site], uncoupled, *state[coupling_site + 1:])
    return _shift_window(before_coupling, outgoing, -1)
