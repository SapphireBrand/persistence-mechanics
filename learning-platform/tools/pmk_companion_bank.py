"""ElectricCompanionSetupFlagCosts on the occupied coordinate-zero seed."""

from math import sqrt
from typing import NamedTuple

from pmk_actual_root_repair import Carrier, transport_reference_seed
from pmk_glued_crossing import carrier_vector, crossing_roots, reflect_pair


class CompanionSlot(NamedTuple):
    glue_class: int
    amplitudes: dict[Carrier, complex]
    visit_flags: tuple[float, ...]


class CompanionBank(NamedTuple):
    active: CompanionSlot
    static: CompanionSlot

    @property
    def setup_flag(self) -> float:
        return (sum(self.active.visit_flags) + sum(self.static.visit_flags)) / 2


def _setup_slot(*, active: bool) -> CompanionSlot:
    # Lean's odd embedding of coordinate zero has coefficient v[0]/sqrt(8).
    seed_class = 0 if active else 1
    carriers = (carrier_vector(seed_class, index) for index in range(8))
    state = {carrier + carrier: carrier[0] for carrier in carriers if carrier[0]}
    flags = []
    for root in crossing_roots():
        after = transport_reference_seed(state, lambda point: reflect_pair(point, root))
        jump_squared = sum((after.get(mode, 0) - state.get(mode, 0))**2 for mode in after.keys() | state.keys())
        flags.append(jump_squared / 32)
        state = after

    amplitudes = {}
    for point, coefficient in state.items():
        x, y, z, w = point[:4]
        amplitudes[x + 2, y + 2, z + 2, w + 2] = coefficient / sqrt(8)
    return CompanionSlot(seed_class + 2, amplitudes, tuple(flags))


def prepare_companion_bank() -> CompanionBank:
    """Run the six-root word on both certified occupied seed slots."""
    return CompanionBank(_setup_slot(active=True), _setup_slot(active=False))
