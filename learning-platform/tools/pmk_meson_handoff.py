"""Shared product records and reversible boundary handoff for mesons."""

from collections.abc import Mapping
from operator import index
from typing import Generic, NamedTuple, TypeVar

from pmk_interface_crossing import InterfaceCrossing, interface_crossing
from pmk_walk_reference_protocol import Amplitudes


Start = TypeVar('Start')


class LightProduct(NamedTuple, Generic[Start]):
    name: str
    charge: int
    start: Start


def meson_handoff(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, products: tuple[LightProduct[Start], ...], scale: int,
) -> tuple[int, *tuple[LightProduct[Start], ...], InterfaceCrossing]:
    """Start all product records on the supplied refresh and cross the boundary."""
    refresh = index(refresh)
    if refresh < 0:
        raise ValueError('The handoff refresh must be nonnegative.')
    crossing = interface_crossing(amplitudes, fine_word, records, scale=scale, exchange=False)
    return refresh, *products, crossing


def positron_neutrino_handoff(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, positron_start: Start, electron_neutrino_start: Start, scale: int,
) -> tuple[int, LightProduct[Start], LightProduct[Start], InterfaceCrossing]:
    """Start a positron and electron neutrino together at the boundary."""
    positron = LightProduct('positron', 1, positron_start)
    neutrino = LightProduct('electron neutrino', 0, electron_neutrino_start)
    handoff, _, _, crossing = meson_handoff(amplitudes, fine_word, records, refresh=refresh,
                                          products=(positron, neutrino), scale=scale)
    return handoff, positron, neutrino, crossing
