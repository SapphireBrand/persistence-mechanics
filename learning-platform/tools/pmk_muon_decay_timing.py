"""Standalone proper-time clock for an eligible Paper V muon decay.

Paper V gives the weak aperture and the G_F² m_mu⁵ scaling. Its
Table II supplies the 2.20 μs muon anchor used here. The caller supplies
the duration of one eligible refresh in seconds.
"""

from math import isfinite, log1p
from random import Random
from typing import Generic, NamedTuple

from pmk_meson_handoff import Start
from pmk_muon_decay import (
    MuonDaughterStarts,
    MuonDecayEvent,
    PositiveMuonDecay,
    PositiveMuonDecayEvent,
    Spinor,
    muon_decay,
)


HBAR_GEV_SECONDS = 6.582119569e-25
PAPER_V_MUON_MASS_MEV = 105.6
PAPER_V_MUON_LIFETIME_SECONDS = 2.20e-6
MUON_DECAY_RATE_PER_SECOND = 1 / PAPER_V_MUON_LIFETIME_SECONDS


class TimedMuonDecay(NamedTuple, Generic[Start]):
    refresh: int  # first successful refresh, counted from 1
    event: MuonDecayEvent[Start]


class TimedPositiveMuonDecay(NamedTuple, Generic[Start]):
    refresh: int
    event: PositiveMuonDecayEvent[Start]


def sample_muon_decay_refresh(rng: Random, *, refresh_seconds: float) -> int:
    """Sample the first successful refresh of an eligible muon."""
    refresh = sample_decay_refresh(rng, rate_per_second=MUON_DECAY_RATE_PER_SECOND, refresh_seconds=refresh_seconds)
    assert refresh is not None
    return refresh


def sample_decay_refresh(rng: Random, *, rate_per_second: float, refresh_seconds: float) -> int | None:
    """Sample the first success with probability 1 - exp(-rate * dt) per refresh."""
    if not isfinite(refresh_seconds) or refresh_seconds <= 0:
        raise ValueError('The refresh duration must be finite and positive.')
    if not isfinite(rate_per_second) or rate_per_second < 0:
        raise ValueError('The decay rate must be finite and nonnegative.')
    if rate_per_second == 0:
        return None
    hazard = rate_per_second * refresh_seconds
    if not isfinite(hazard) or hazard == 0:
        raise ValueError('The decay hazard per refresh must be finite and positive.')

    # Invert geometric survival in one draw. Divide as an integer ratio
    # so rounding the quotient cannot skip refreshes at large counts.
    sample_numerator, sample_denominator = (-log1p(-rng.random())).as_integer_ratio()
    hazard_numerator, hazard_denominator = hazard.as_integer_ratio()
    return (sample_numerator * hazard_denominator) // (sample_denominator * hazard_numerator) + 1


def sample_timed_muon_decay_event(
    muon_spinor: Spinor, fine_word: int, records: tuple[int, ...],
    *, rng: Random, scale: int, refresh_seconds: float,
    daughter_starts: MuonDaughterStarts[Start] | None = None,
) -> TimedMuonDecay[Start]:
    """Schedule the crossing and carry any supplied daughter starts."""
    refresh = sample_muon_decay_refresh(rng, refresh_seconds=refresh_seconds)
    event = MuonDecayEvent(muon_decay(muon_spinor, fine_word, records, scale=scale), daughter_starts)
    return TimedMuonDecay(refresh, event)


def sample_timed_positive_muon_decay_event(
    muon_spinor: Spinor, fine_word: int, records: tuple[int, ...],
    *, rng: Random, scale: int, refresh_seconds: float,
    daughter_starts: MuonDaughterStarts[Start] | None = None,
) -> TimedPositiveMuonDecay[Start]:
    """Use the Paper V muon clock and the charge-conjugate handoff."""
    refresh = sample_muon_decay_refresh(rng, refresh_seconds=refresh_seconds)
    decay = PositiveMuonDecay(*muon_decay(muon_spinor, fine_word, records, scale=scale))
    event = PositiveMuonDecayEvent(decay, daughter_starts)
    return TimedPositiveMuonDecay(refresh, event)
