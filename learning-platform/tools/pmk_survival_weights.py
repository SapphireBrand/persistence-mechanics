"""Finite-history survival weighting from Paper II, Section II.A, Eqs. (2)–(3)."""

from collections.abc import Hashable, Iterable, Mapping
from math import exp, fsum, isfinite, log
from typing import NamedTuple, TypeVar


HistoryId = TypeVar('HistoryId', bound=Hashable)


class HistoryWeight(NamedTuple):
    total_cost: float
    probability: float
    log_probability: float


def _total_cost(events: Iterable[float]) -> float:
    costs = tuple(events)
    if not all(isfinite(cost) for cost in costs):
        raise ValueError('Each event cost must be finite.')
    try:
        return fsum(costs)
    except OverflowError as exc:
        raise ValueError('The total history cost must fit in a finite float.') from exc


def survival_weights(
    histories: Mapping[HistoryId, Iterable[float]], *, beta: float,
) -> dict[HistoryId, HistoryWeight]:
    """Sum event costs and normalize exp(-beta * total_cost) over the histories.

    Histories have equal prior weight. An empty history has zero cost and
    beta=0 assigns uniform probabilities. The log probabilities can retain
    suppressed weights after ordinary probabilities underflow.
    """
    if not isfinite(beta) or beta < 0:
        raise ValueError('Inverse tolerance beta must be finite and nonnegative.')
    if not histories:
        raise ValueError('Supply at least one history.')

    totals = {label: _total_cost(events) for label, events in histories.items()}
    minimum = min(totals.values())
    scores = {}
    for label, total in totals.items():
        gap = total - minimum
        # Subtract the minimum before exponentiating. Scale first only if
        # subtracting two finite costs overflows the floating-point range.
        scores[label] = -beta * gap if isfinite(gap) else beta * minimum - beta * total

    shifted_weights = {label: exp(score) for label, score in scores.items()}
    normalizer = fsum(shifted_weights.values())
    log_normalizer = log(normalizer)
    return {
        label: HistoryWeight(total, shifted_weights[label] / normalizer, scores[label] - log_normalizer)
        for label, total in totals.items()
    }
