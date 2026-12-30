"""RootCollisionRoutes.lean as a local rule on two optional payloads.

The caller supplies the collision choice and the isolated-packet gate.
The macro routes complete payloads, including any labels they carry.
"""

from typing import TypeVar

from pmk_cycle import exchange_ports


Payload = TypeVar('Payload')
Ports = tuple[Payload | None, Payload | None]


def root_collision_routes(
    ports: Ports[Payload], *, exchange_collision: bool, gate: bool,
) -> Ports[Payload]:
    """Pass or exchange two packets. With one packet, use its separate gate."""
    first, second = ports
    if first is None and second is None:
        return ports
    exchange = exchange_collision if first is not None and second is not None else gate
    return exchange_ports(ports) if exchange else ports


def full_collision_update(
    ports: Ports[Payload], marker: bool, *, exchange_collision: bool, gate: bool,
) -> tuple[Ports[Payload], bool]:
    """Route the ports and toggle the local marker for a single packet."""
    first, second = ports
    single_packet = (first is None) != (second is None)
    routed = root_collision_routes(ports, exchange_collision=exchange_collision, gate=gate)
    return routed, marker ^ single_packet
