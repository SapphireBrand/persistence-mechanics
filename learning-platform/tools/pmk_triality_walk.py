"""TrialityWalk on the carrier pair of each placed generation.

Lean's placed_class_table selects two glue classes per generation key.
TypedModes.onSites acts on the spin and wall amplitudes with the identity
on the carrier and generation. Each (generation key, box-coordinate carrier
label) therefore indexes its own periodic (nx, ny, nz, 8) field. An omitted
carrier has zero amplitude everywhere.

TrialityWalk.lean supplies the typed coefficients. This macro uses Paper
II's corrected Wilson split to choose an evolution from those spacetime
operators, with one shared angle and no assigned service ticks.
"""

from collections.abc import Callable, Mapping

import numpy as np

from pmk_actual_root_repair import CONJUGATE_SPINOR_CARRIERS, SPINOR_CARRIERS, VECTOR_CARRIERS, Carrier
from pmk_bound_clock import BETA, I2, RootRotation, periodic_spinor_field
from pmk_wilson_split import CUBIC_AXES, apply_wilson_split_periodic


# TrialityWalk.lean key_index_table and placed_class_table, in placed order.
PLACED_GENERATION_KEYS = ((0, 1), (1, 0), (1, 1))
GENERATION_ZERO_CARRIERS = VECTOR_CARRIERS | SPINOR_CARRIERS
PLACED_GENERATION_CARRIERS = {
    0: GENERATION_ZERO_CARRIERS,
    1: SPINOR_CARRIERS | CONJUGATE_SPINOR_CARRIERS,
    2: VECTOR_CARRIERS | CONJUGATE_SPINOR_CARRIERS,
}
GenerationKey = tuple[int, int]
CarrierField = Mapping[Carrier, np.ndarray]


def _on_sites(
    field: CarrierField, operation: Callable[[np.ndarray], np.ndarray], placed_generation: int,
) -> dict[Carrier, np.ndarray]:
    if placed_generation not in PLACED_GENERATION_CARRIERS:
        raise ValueError('The placed generation must be 0, 1, or 2.')
    if not field.keys() <= PLACED_GENERATION_CARRIERS[placed_generation]:
        raise ValueError(f'The field contains a carrier outside placed generation {placed_generation}.')

    blocks = {carrier: periodic_spinor_field(block) for carrier, block in field.items()}
    if len({block.shape for block in blocks.values()}) > 1:
        raise ValueError('All carriers must use the same periodic lattice shape.')
    return {carrier: operation(block) for carrier, block in blocks.items()}


def typed_wilson(
    field: CarrierField, r: complex, *, placed_generation: int = 0,
) -> dict[Carrier, np.ndarray]:
    """Apply Lean's on-site Wilson coefficient −rβ₈/2 to each carrier."""
    matrix = -(r / 2) * BETA
    return _on_sites(field, lambda block: block @ matrix.T, placed_generation)


def typed_link(
    field: CarrierField, axis: int, *, placed_generation: int = 0,
) -> dict[Carrier, np.ndarray]:
    """Apply Lean's on-site link coefficient for x, y, or z (indices 0–2)."""
    if axis not in range(len(CUBIC_AXES)):
        raise ValueError('The link axis must be 0, 1, or 2.')
    rotation = RootRotation(None, CUBIC_AXES[axis], 0.0)
    matrix = np.kron(I2, rotation.link_coefficient())
    return _on_sites(field, lambda block: block @ matrix.T, placed_generation)


def triality_walk(
    field: CarrierField, tau: float, *, placed_generation: int = 0,
) -> dict[Carrier, np.ndarray]:
    """Apply the seven-factor corrected split independently for each carrier."""
    return _on_sites(field, lambda block: apply_wilson_split_periodic(block, tau), placed_generation)


def triality_walk_generations(
    field: Mapping[GenerationKey, CarrierField], tau: float,
) -> dict[GenerationKey, dict[Carrier, np.ndarray]]:
    """Apply the walk to a field keyed first by generation key, then by carrier."""
    return {
        key: triality_walk(carriers, tau, placed_generation=PLACED_GENERATION_KEYS.index(key))
        for key, carriers in field.items()
    }
