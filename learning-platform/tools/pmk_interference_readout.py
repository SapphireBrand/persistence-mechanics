"""Paper II, Section II.B.a, Eq. (5), on a common orthonormal mode basis.

The input branches are independently normalized. Splitting and recombining
with equal weights gives (reference ± live) / 2. A minus-port outcome is
the repair flag. The readout returns its probability and both output states.
The controller samples the probe outcome and applies ActualRootRepair to a
supplied node register on a minus outcome. The accounting treats comparison
as a fixed cost and repair as a conditional cost.
"""

from collections.abc import Callable, Iterable, Mapping, Sequence
from fractions import Fraction
from math import fsum, isclose, isfinite
from typing import Generic, Hashable, NamedTuple, TypeVar

from pmk_actual_root_repair import VECTOR_CARRIERS, Carrier, actual_root_repair
from pmk_walk_reference_protocol import (
    LIVE_CARRIERS,
    RECORD_CARRIERS,
    WALK_CARRIERS,
    Amplitudes,
    Site,
    stream_hop,
)


Mode = TypeVar('Mode', bound=Hashable)
PortAmplitude = TypeVar('PortAmplitude', complex, Fraction)


class InterferenceReadout(NamedTuple, Generic[Mode]):
    plus: dict[Mode, complex]
    minus: dict[Mode, complex]
    plus_probability: float
    repair_probability: float


class RepairCost(NamedTuple):
    comparison_cost: float
    cost_per_flag: float
    expected_repair_cost: float

    @property
    def expected_total_cost(self) -> float:
        return self.comparison_cost + self.expected_repair_cost


class FlaggedRepair(NamedTuple):
    amplitudes: dict[Carrier, complex]
    repair_flag: bool
    cost: RepairCost

    @property
    def incurred_repair_cost(self) -> float:
        return self.cost.cost_per_flag if self.repair_flag else 0.0


def repair_cost_accounting(
    repair_probability: float, *, comparison_cost: float, primitive_cost: float,
    events_per_repair: int = 1,
) -> RepairCost:
    """Return the baseline B and expected flagged work c0 × m × p_flag."""
    if not 0 <= repair_probability <= 1:
        raise ValueError('The repair probability must be between zero and one.')
    if not isfinite(comparison_cost) or comparison_cost < 0:
        raise ValueError('The comparison cost must be finite and nonnegative.')
    cost_per_flag, expected = price_comparison_weight(
        repair_probability, primitive_cost=primitive_cost, events_per_repair=events_per_repair,
    )
    return RepairCost(comparison_cost, cost_per_flag, expected)


def price_comparison_weight(
    weight: float, *, primitive_cost: float, events_per_repair: int = 1,
) -> tuple[float, float]:
    """Return the event price c0 × m and the charge at the supplied weight."""
    if not isfinite(weight) or weight < 0:
        raise ValueError('The comparison weight must be finite and nonnegative.')
    if not isfinite(primitive_cost) or primitive_cost < 0:
        raise ValueError('The primitive cost must be finite and nonnegative.')
    if not isinstance(events_per_repair, int) or events_per_repair < 1:
        raise ValueError('The repair must account for a positive integer number of primitive events.')
    cost_per_flag = primitive_cost * events_per_repair
    return cost_per_flag, cost_per_flag * weight


def flagged_root_repair(
    amplitudes: Mapping[Carrier, complex], readout: InterferenceReadout[Mode], *,
    draw: float, comparison_cost: float, primitive_cost: float, events_per_repair: int = 1,
) -> FlaggedRepair:
    """Use a uniform probe draw in [0, 1) to govern a supplied node register.

    A minus flag executes one root reflection. The event count prices that
    invocation. The node register holds its live data and prepared record.
    """
    if not amplitudes.keys() <= VECTOR_CARRIERS:
        raise ValueError('ActualRootRepair requires vector-class carrier labels.')
    if not 0 <= draw < 1:
        raise ValueError('The probe draw must be in [0, 1).')

    cost = repair_cost_accounting(
        readout.repair_probability, comparison_cost=comparison_cost,
        primitive_cost=primitive_cost, events_per_repair=events_per_repair,
    )
    repair_flag = draw < readout.repair_probability
    updated = actual_root_repair(amplitudes) if repair_flag else dict(amplitudes)
    return FlaggedRepair(updated, repair_flag, cost)


def squared_amplitude_norm(amplitudes: Iterable[complex]) -> float:
    return fsum(a.real * a.real + a.imag * a.imag for a in amplitudes)


def interference_readout(
    reference: Mapping[Mode, complex], live: Mapping[Mode, complex],
) -> InterferenceReadout[Mode]:
    """Compare normalized branches aligned to the same labels. Absent modes are zero."""
    if not all(isclose(squared_amplitude_norm(branch.values()), 1.0, rel_tol=1e-12)
               for branch in (reference, live)):
        raise ValueError('Both interference branches must have unit norm.')

    plus, minus = interference_ports(reference, live)
    # Clip roundoff at the upper endpoint for normalized floating-point inputs.
    plus_weight = squared_amplitude_norm(plus.values())
    minus_weight = squared_amplitude_norm(minus.values())
    return InterferenceReadout(plus, minus, min(1.0, plus_weight), min(1.0, minus_weight))


def interference_ports(
    reference: Mapping[Mode, PortAmplitude], live: Mapping[Mode, PortAmplitude],
) -> tuple[dict[Mode, PortAmplitude], dict[Mode, PortAmplitude]]:
    """Apply the linear splitter to the entire mode bank, preserving its labels."""
    modes = reference.keys() | live.keys()
    plus = {mode: (reference.get(mode, 0) + live.get(mode, 0)) / 2 for mode in modes}
    minus = {mode: (reference.get(mode, 0) - live.get(mode, 0)) / 2 for mode in modes}
    return plus, minus


def uniform_repair_probability(
    basis: Sequence[Mode], transport: Callable[[Mapping[Mode, complex]], Mapping[Mode, complex]],
) -> float:
    """Average the minus-port probability over a finite basis and supplied unitary."""
    modes = set(basis)
    if not modes or len(modes) != len(basis):
        raise ValueError('Provide a nonempty basis of distinct mode labels.')

    probabilities = []
    for mode in basis:
        reference = {mode: 1 + 0j}
        live = transport(reference.copy())
        if not live.keys() <= modes:
            raise ValueError('The supplied transport must stay in the basis.')
        probabilities.append(interference_readout(reference, live).repair_probability)
    return fsum(probabilities) / len(basis)


def stream_interference_readout(
    state: Mapping[Site, Amplitudes], forward: Mapping[Site, Site],
) -> InterferenceReadout[tuple[Site, int]]:
    """Compare one hop of the live and prepared record streams.

    Load the record seed with prepare_reference_at before the hop. The two
    carrier doublets use the same output chart, indexed by site and sign
    (+1 or -1). Amplitudes at distinct sites or signs stay orthogonal.
    """
    if any(not block.keys() <= WALK_CARRIERS for block in state.values()):
        raise ValueError('Stream interference requires the four moving carrier labels.')
    arrived = stream_hop(state, forward)
    live = {(site, sign): block[carrier] for site, block in arrived.items()
            for sign, carrier in zip((1, -1), LIVE_CARRIERS, strict=True) if carrier in block}
    reference = {(site, sign): block[carrier] for site, block in arrived.items()
                 for sign, carrier in zip((1, -1), RECORD_CARRIERS, strict=True) if carrier in block}
    return interference_readout(reference, live)
