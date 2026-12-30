"""Paper V's electron boundary route on Lean's glued wire register.

ProtocolInventory supplies the electron endpoints and their boundary anchor.
ControlledGluedRegister supplies the opposite-wall crossing. A call makes one
crossing, and a second call returns the packet. Physical admission and the
timing of a crossing belong to the caller.
"""

from collections.abc import Mapping
from typing import Generic, NamedTuple

from pmk_wire_schedule import Amplitude, WireLabel, glued_crossing_amplitudes


class ElectronSingletState(NamedTuple, Generic[Amplitude]):
    wire: WireLabel
    amplitudes: dict[int, Amplitude]

    @property
    def charge(self) -> int:
        return -1

    @property
    def boundary_euler_characteristic(self) -> int:
        return 2

    @property
    def colour_bulk(self) -> bool:
        return False


def electron_singlet_route(wire: WireLabel, amplitudes: Mapping[int, Amplitude]) -> ElectronSingletState[Amplitude]:
    """Exchange electron walls, transporting amplitudes by signed carrier index."""
    if wire.protocol != 'electron':
        raise ValueError('The singlet route requires an electron wire.')
    return ElectronSingletState(*glued_crossing_amplitudes(wire, amplitudes))
