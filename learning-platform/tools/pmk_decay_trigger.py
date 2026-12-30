"""Paper V ledger-crisis and topological-lock prototype for muons and electrons.

The ledger tracks write demand before admission. Physical drag is evaluated
when priced maintenance updates and a separate cost budget are supplied.
A known drag budget breach or oversubscription of the 16 active channels
triggers the local crisis.
The first eligible crisis executes the handoff in that refresh. When no
traffic trace is available, the muon lifetime clock samples the arrival
of one crisis as an aggregate model of background traffic.
"""

from collections.abc import Iterable
from dataclasses import dataclass
from math import isfinite
from random import Random
from typing import NamedTuple

from pmk_muon_decay import ELECTRON_MASS_MEV, MUON, MUON_MASS_MEV, PRODUCTS, Lepton, MuonDecayEvent, Spinor, muon_decay
from pmk_muon_decay_timing import sample_muon_decay_refresh
from pmk_packet_admission import ACTIVE_CHANNELS


ELECTRON = PRODUCTS[0]
# Paper V compares routing latency through the mass hierarchy.
_LATENCY = {ELECTRON: ELECTRON_MASS_MEV, MUON: MUON_MASS_MEV}


@dataclass(frozen=True)
class EntropicDrag:
    """Independent cost inputs for one refresh in a common accounting unit."""

    complexity: float
    transitions: int
    toll_per_transition: float
    budget: float
    background_drag: float = 0.0

    def __post_init__(self) -> None:
        if not isinstance(self.transitions, int) or self.transitions < 0:
            raise ValueError('The maintenance transition count must be a nonnegative integer.')
        for value in (self.complexity, self.toll_per_transition, self.budget, self.background_drag):
            if not isfinite(value) or value < 0:
                raise ValueError('Complexity, toll, budget, and background drag must be finite and nonnegative.')

    @property
    def cost(self) -> float:
        """Integrate ξ K λ over the refresh and add the supplied background cost."""
        return self.toll_per_transition * self.complexity * self.transitions + self.background_drag


@dataclass(frozen=True)
class LocalDecayLedger:
    requested_writes: int
    background_writes: int = 0
    entropic_drag: EntropicDrag | None = None

    def __post_init__(self) -> None:
        for count in (self.requested_writes, self.background_writes):
            if not isinstance(count, int) or count < 0:
                raise ValueError('Write counts must be nonnegative integers.')


class DecayDecision(NamedTuple):
    drag: float | None
    writes: int
    drag_over_budget: bool | None
    writes_over_capacity: bool
    successor: Lepton | None

    @property
    def crisis(self) -> bool:
        return self.writes_over_capacity or self.drag_over_budget is True

    @property
    def locked(self) -> bool:
        return self.successor is None

    @property
    def eligible(self) -> bool:
        return self.crisis and not self.locked


def assess_decay(particle: Lepton, ledger: LocalDecayLedger) -> DecayDecision:
    """Find a compatible lower-latency route and report the local ledger state."""
    if particle not in _LATENCY:
        raise ValueError('The decay trigger supports the electron and negative muon.')
    candidates = (
        candidate for candidate in _LATENCY
        if _LATENCY[candidate] < _LATENCY[particle]
        and candidate.charge == particle.charge
        and candidate.color == particle.color
        and candidate.twice_spin == particle.twice_spin
    )
    successor = min(candidates, key=_LATENCY.__getitem__, default=None)
    writes = ledger.requested_writes + ledger.background_writes
    if ledger.entropic_drag is None:
        return DecayDecision(None, writes, None, writes > ACTIVE_CHANNELS, successor)
    drag = ledger.entropic_drag.cost
    return DecayDecision(drag, writes, drag > ledger.entropic_drag.budget, writes > ACTIVE_CHANNELS, successor)


class TriggeredDecay(NamedTuple):
    trigger_refresh: int
    decision: DecayDecision
    event: MuonDecayEvent

    @property
    def decay_refresh(self) -> int:
        """The handoff happens on the crisis refresh."""
        return self.trigger_refresh


def _handoff(
    refresh: int, decision: DecayDecision, spinor: Spinor, fine_word: int, records: tuple[int, ...], *, scale: int,
) -> TriggeredDecay:
    event = MuonDecayEvent(muon_decay(spinor, fine_word, records, scale=scale))
    return TriggeredDecay(refresh, decision, event)


def ledger_triggered_decay(
    particle: Lepton, ledgers: Iterable[LocalDecayLedger],
    spinor: Spinor, fine_word: int, records: tuple[int, ...], *, scale: int,
) -> TriggeredDecay | None:
    """Perform the handoff at the first eligible crisis in the supplied traffic trace."""
    for refresh, ledger in enumerate(ledgers, start=1):
        decision = assess_decay(particle, ledger)
        if decision.locked:
            return None  # The topology is independent of future ledger demand.
        if decision.eligible:
            return _handoff(refresh, decision, spinor, fine_word, records, scale=scale)
    return None


def sample_ledger_triggered_decay(
    particle: Lepton, crisis_ledger: LocalDecayLedger,
    spinor: Spinor, fine_word: int, records: tuple[int, ...],
    *, rng: Random, scale: int, refresh_seconds: float,
) -> TriggeredDecay | None:
    """Sample when traffic first reaches the supplied crisis ledger, then hand off."""
    decision = assess_decay(particle, crisis_ledger)
    if not decision.eligible:
        return None
    crisis_refresh = sample_muon_decay_refresh(rng, refresh_seconds=refresh_seconds)
    return _handoff(crisis_refresh, decision, spinor, fine_word, records, scale=scale)
