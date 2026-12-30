"""Local carrier microcode for reference preparation and ActualRootRepair.

The primitive reflects the eight carrier labels of a chosen glue class
in e0 - e1. The node protocol defaults to the vector class. A prepared
reference on its record modes makes the swap a repair, and the record
then retains the old live amplitudes.

The mathematical operation is atomic and its own inverse. A physical
duration, service address and publication rule are scheduler inputs.

RootReferencePreparation applies the same operation to a supplied seed
supported on the positive live carrier. The result is supported on the
positive record carrier and preserves the seed's complex amplitude.
"""

from collections.abc import Callable, Hashable, Mapping
from itertools import product
from typing import TypeVar


Carrier = tuple[int, int, int, int]
Mode = TypeVar('Mode', bound=Hashable)
Amplitude = TypeVar('Amplitude')


def transport_reference_seed(
    seed: Mapping[Mode, Amplitude], transport: Callable[[Mode], Mode],
) -> dict[Mode, Amplitude]:
    """Apply a basis permutation to an occupied reference seed."""
    return {transport(mode): amplitude for mode, amplitude in seed.items()}


def root_pulse(pair: tuple[complex, complex], spectral_phase: complex) -> tuple[complex, complex]:
    """Apply P+ + z P- to two amplitudes exchanged by a root reflection."""
    first, second = pair
    even = (first + second) / 2
    odd = spectral_phase * (first - second) / 2
    return even + odd, even - odd


def reflect_01(carrier: Carrier) -> Carrier:
    """Reflect a carrier in e0 - e1 by exchanging its first two coordinates."""
    x, y, z, w = carrier
    return y, x, z, w


# Lean's box encoding adds 2 to each doubled lattice coordinate.
LIVE_CARRIERS: tuple[Carrier, Carrier] = ((4, 2, 2, 2), (0, 2, 2, 2))
RECORD_CARRIERS = tuple(map(reflect_01, LIVE_CARRIERS))
VECTOR_CARRIERS = frozenset(
    tuple(extreme if coordinate == axis else 2 for coordinate in range(4))
    for axis in range(4) for extreme in (0, 4)
)
# The two spinor classes have doubled coordinates ±1. Their sums are
# respectively 0 and 2 modulo 4, also true after adding the box offset.
HALF_INTEGER_CARRIERS = frozenset(product((1, 3), repeat=4))
SPINOR_CARRIERS = frozenset(carrier for carrier in HALF_INTEGER_CARRIERS if sum(carrier) % 4 == 0)
CONJUGATE_SPINOR_CARRIERS = HALF_INTEGER_CARRIERS - SPINOR_CARRIERS
GLUE_CLASS_CARRIERS = {1: VECTOR_CARRIERS, 2: SPINOR_CARRIERS, 3: CONJUGATE_SPINOR_CARRIERS}


def actual_root_repair(
    amplitudes: Mapping[Carrier, complex], *, glue_class: int = 1,
) -> dict[Carrier, complex]:
    """Reflect a glue class in box coordinates. Missing amplitudes are zero."""
    if glue_class not in GLUE_CLASS_CARRIERS:
        raise ValueError('The glue class must be 1 (vector), 2 (spinor), or 3 (conjugate spinor).')
    if not amplitudes.keys() <= GLUE_CLASS_CARRIERS[glue_class]:
        raise ValueError(f'The reflection requires carrier labels in glue class {glue_class}.')
    return transport_reference_seed(amplitudes, reflect_01)


def root_reference_preparation(seed: Mapping[Carrier, complex]) -> dict[Carrier, complex]:
    """Load a supplied positive live seed into the positive record mode."""
    positive_live = LIVE_CARRIERS[0]
    if seed.get(positive_live, 0) == 0 or any(
        carrier != positive_live and amplitude != 0 for carrier, amplitude in seed.items()
    ):
        raise ValueError('The seed must have nonzero amplitude only on the positive live carrier.')
    return actual_root_repair(seed)
