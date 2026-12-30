"""WalkReferenceProtocol.lean in the four moving vector-class carrier modes.

The macro runs hop, coin, phase, and coupling in execution order. The
caller supplies the finite site permutation and the coupling site. The
permutation specifies the forward route and its inverse the reverse route.
Reference preparation is a separate operation on a supplied seed.
"""

from collections.abc import Mapping
from typing import Hashable, TypeVar

from pmk_actual_root_repair import (
    LIVE_CARRIERS,
    RECORD_CARRIERS,
    VECTOR_CARRIERS,
    Carrier,
    actual_root_repair,
    root_reference_preparation,
)


Site = TypeVar('Site', bound=Hashable)
Payload = TypeVar('Payload')
Amplitudes = Mapping[Carrier, complex]
LIVE_PLUS, LIVE_MINUS = LIVE_CARRIERS
RECORD_PLUS, RECORD_MINUS = RECORD_CARRIERS
WALK_CARRIERS = frozenset(LIVE_CARRIERS + RECORD_CARRIERS)


def _check_carriers(state: Mapping[Site, Amplitudes]) -> None:
    if any(not amplitudes.keys() <= WALK_CARRIERS for amplitudes in state.values()):
        raise ValueError('The walk field requires the four moving vector-class carriers.')


def prepare_reference_at(
    state: Mapping[Site, Amplitudes], seed_site: Site,
) -> dict[Site, dict[Carrier, complex]]:
    """Load a supplied seed at one site so it can travel in the record stream."""
    _check_carriers(state)
    prepared = root_reference_preparation(state[seed_site])
    result = {site: dict(amplitudes) for site, amplitudes in state.items()}
    result[seed_site] = prepared
    return result


def shift_stream(state: Mapping[Site, Payload], forward: Mapping[Site, Site]) -> dict[Site, Payload]:
    """Move whole values along a supplied permutation of their positions."""
    if forward.keys() != state.keys() or set(forward.values()) != state.keys():
        raise ValueError('The forward route must be a permutation of the field sites.')
    return {target: state[source] for source, target in forward.items()}


def stream_hop(
    state: Mapping[Site, Amplitudes], forward: Mapping[Site, Site],
) -> dict[Site, dict[Carrier, complex]]:
    """Shift live amplitudes forward and record amplitudes in reverse."""
    live_sources = shift_stream(state, forward)
    if any(not amplitudes.keys() <= VECTOR_CARRIERS for amplitudes in state.values()):
        raise ValueError('The stream hop requires vector-class carrier labels.')

    return {
        site: {
            **{c: a for c, a in amplitudes.items() if c not in WALK_CARRIERS},
            **{c: a for c, a in live_sources[site].items() if c in LIVE_CARRIERS},
            **{c: a for c, a in state[forward[site]].items() if c in RECORD_CARRIERS},
        }
        for site, amplitudes in state.items()
    }


def _hop(
    state: Mapping[Site, Amplitudes], forward: Mapping[Site, Site],
) -> dict[Site, dict[Carrier, complex]]:
    """Apply the axis-2 pi/2 pulse before the beta coin."""
    # The pulse is i * beta * transport in this basis. Beta exchanges
    # the two stream doublets with opposite phases for the two signs.
    return {
        site: {
            LIVE_PLUS: -amplitudes.get(RECORD_PLUS, 0),
            LIVE_MINUS: amplitudes.get(RECORD_MINUS, 0),
            RECORD_PLUS: amplitudes.get(LIVE_PLUS, 0),
            RECORD_MINUS: -amplitudes.get(LIVE_MINUS, 0),
        }
        for site, amplitudes in stream_hop(state, forward).items()
    }


def _coin(state: Mapping[Site, Amplitudes]) -> dict[Site, dict[Carrier, complex]]:
    """Apply the on-site beta coin in the live/record basis."""
    return {
        site: {
            LIVE_PLUS: 1j * amplitudes[RECORD_PLUS],
            LIVE_MINUS: -1j * amplitudes[RECORD_MINUS],
            RECORD_PLUS: -1j * amplitudes[LIVE_PLUS],
            RECORD_MINUS: 1j * amplitudes[LIVE_MINUS],
        }
        for site, amplitudes in state.items()
    }


def _phase(state: Mapping[Site, Amplitudes]) -> dict[Site, dict[Carrier, complex]]:
    """Apply the program's common phase of -i."""
    return {site: {carrier: -1j * amplitude for carrier, amplitude in amplitudes.items()}
            for site, amplitudes in state.items()}


def walk_reference_protocol(
    state: Mapping[Site, Amplitudes], forward: Mapping[Site, Site], coupling_site: Site,
) -> dict[Site, dict[Carrier, complex]]:
    """Run one macro update. Missing amplitudes in the input field are zero."""
    _check_carriers(state)
    if coupling_site not in state:
        raise ValueError('The coupling site must belong to the field.')

    hopped = _hop(state, forward)
    coined = _coin(hopped)
    result = _phase(coined)
    # RootWalkEncoding.root_gamma identifies this coupling with the same
    # vector-class reflection as ActualRootRepair.
    result[coupling_site] = actual_root_repair(result[coupling_site])
    return result
