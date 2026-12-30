"""Shared colour-bulk leg and glued wall crossing for the quark routes."""

from collections.abc import Mapping

from pmk_wire_schedule import Amplitude, WireLabel, glued_crossing_amplitudes


def colour_wall_route(
    wire: WireLabel, amplitudes: Mapping[tuple[int, int], Amplitude], *, colour_exchange: tuple[int, int],
) -> tuple[WireLabel, dict[tuple[int, int], Amplitude]]:
    """Transpose channel colours, then carry each signed bank across the wall."""
    first, second = colour_exchange
    colours = range(3)
    if first not in colours or second not in colours or any(colour not in colours for colour, _ in amplitudes):
        raise ValueError('Expected colour indices 0–2.')

    exchanged = {first: second, second: first}
    carried = {}
    for colour in colours:
        target = exchanged.get(colour, colour)
        branch = {index: amplitude for (source, index), amplitude in amplitudes.items() if source == colour}
        crossed, moved = glued_crossing_amplitudes(wire, branch, colour=target)
        carried.update({(target, index): amplitude for index, amplitude in moved.items()})
    return crossed, carried
