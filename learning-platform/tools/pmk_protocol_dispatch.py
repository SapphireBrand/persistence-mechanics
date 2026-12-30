"""Standalone dispatch for Paper V's four routes and Lean's 16 channels."""

from collections.abc import Hashable, Mapping
from typing import Generic, NamedTuple, TypeVar

from pmk_down_quark_route import down_quark_route
from pmk_electron_singlet import electron_singlet_route
from pmk_neutrino_bypass import NeutralSite, NeutralWirePacket, neutrino_bypass
from pmk_up_quark_route import up_quark_route
from pmk_wire_schedule import Amplitude, WireLabel


Site = TypeVar('Site', bound=Hashable)


class ChannelCode(NamedTuple):
    active: bool
    signed_label: int


class Channel(NamedTuple):
    code: ChannelCode
    protocol: str | None
    colour: int | None = None

    @property
    def handedness(self) -> str:
        return 'left' if self.code.active else 'right'


ACTIVE_NEUTRINO = ChannelCode(True, 0)
STERILE_VACANCY = ChannelCode(False, 0)


def _wall_channels(active: bool) -> tuple[Channel, ...]:
    # ControlledGluedRegister.labelIndex reserves 0/1 for the lepton axis.
    return (
        Channel(ChannelCode(active, 0), 'neutrino' if active else None),
        Channel(ChannelCode(active, 1), 'electron'),
        *(Channel(ChannelCode(active, 2 * (colour + 1) + sign), protocol, colour)
          for colour in range(3) for sign, protocol in enumerate(('up', 'down'))),
    )


CHANNEL_INVENTORY = {channel.code: channel for active in (False, True) for channel in _wall_channels(active)}


class WirePacket(NamedTuple, Generic[Amplitude]):
    wire: WireLabel
    amplitudes: Mapping[int, Amplitude]


class ProtocolSite(NamedTuple, Generic[Amplitude]):
    packets: Mapping[ChannelCode, WirePacket[Amplitude]]
    sterile: NeutralWirePacket[Amplitude] | None = None


def dispatch_protocols(
    state: Mapping[Site, ProtocolSite[Amplitude]], forward: Mapping[Site, Site], *, colour_exchange: tuple[int, int],
    reverse: bool = False,
) -> dict[Site, ProtocolSite[Amplitude]]:
    """Run one local wall exchange and one active-neutrino stream step.

    The inverse uses the same colour exchange and reverses the supplied site
    stream. Static sterile register data stays at its original site.
    """
    first, second = colour_exchange
    if first not in range(3) or second not in range(3):
        raise ValueError('Expected colour indices 0–2.')
    exchanged = {first: second, second: first}
    local: dict[Site, dict[ChannelCode, WirePacket[Amplitude]]] = {site: {} for site in state}
    neutral = {}
    quark_routes = {'up': up_quark_route, 'down': down_quark_route}

    for site, cell in state.items():
        active = None
        for code, packet in cell.packets.items():
            channel = CHANNEL_INVENTORY.get(code)
            if channel is None:
                raise ValueError('Unknown channel code.')
            if channel.protocol is None:
                raise ValueError('The sterile vacancy is reserved outside the payload channels.')
            wire, amplitudes = packet
            protocol = 'neutral' if channel.protocol == 'neutrino' else channel.protocol
            if wire.active != channel.code.active or wire.protocol != protocol:
                raise ValueError('Wire protocol and handedness must match the channel inventory.')
            if code == ACTIVE_NEUTRINO:
                active = NeutralWirePacket(wire, amplitudes)
            elif channel.colour is None:
                result = electron_singlet_route(wire, amplitudes)
                local[site][ChannelCode(result.wire.active, channel.code.signed_label)] = WirePacket(*result)
            else:
                result = quark_routes[protocol](
                    wire, {(channel.colour, index): amplitude for index, amplitude in amplitudes.items()},
                    colour_exchange=colour_exchange,
                )
                colour = exchanged.get(channel.colour, channel.colour)
                signed_label = 2 * (colour + 1) + channel.code.signed_label % 2
                local[site][ChannelCode(result.wire.active, signed_label)] = WirePacket(
                    result.wire, {index: amplitude for (_, index), amplitude in result.amplitudes.items()},
                )
        neutral[site] = NeutralSite(active, cell.sterile)

    arrivals = neutrino_bypass(neutral, forward, reverse=reverse)
    for site, cell in arrivals.items():
        if cell.active is not None:
            local[site][ACTIVE_NEUTRINO] = WirePacket(*cell.active)
    return {site: ProtocolSite(packets, arrivals[site].sterile) for site, packets in local.items()}
