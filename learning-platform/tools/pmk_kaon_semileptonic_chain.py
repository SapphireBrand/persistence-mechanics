"""Charged-kaon semileptonic chains using Lean's leading-order width."""

from collections.abc import Mapping
from math import log, pi
from random import Random
from typing import Generic, NamedTuple, TypeVar

from pmk_actual_root_repair import Carrier
from pmk_charged_pion_timing import LEAN_ELECTRON_TIME_SECONDS, LEAN_FERMI_ELECTRON_UNITS
from pmk_ckm import ckm_matrix
from pmk_interface_crossing import InterfaceCrossing
from pmk_kaon_transition import (
    BoundChargedKaon, ChargedKaonSemileptonicMuonTransition, ChargedKaonSemileptonicTransition,
    charged_kaon_semileptonic_muon_transition, charged_kaon_semileptonic_transition, undo_charged_kaon_transition,
)
from pmk_meson_handoff import LightProduct
from pmk_meson_loop import JointMode
from pmk_muon_decay import ELECTRON_MASS_MEV, Spinor, undo_muon_decay
from pmk_muon_decay_timing import TimedPositiveMuonDecay, sample_decay_refresh, sample_timed_positive_muon_decay_event
from pmk_pion_transition import (
    NEUTRAL_PION_MASS_MEV, DalitzStarts, NeutralPionDalitzTransition, NeutralPionDoubleDalitzTransition, NeutralPionState,
    NeutralPionTransition, NeutralPionTwoPhotonTransition, sample_timed_neutral_pion_decay, undo_neutral_pion_transition,
)
from pmk_walk_reference_protocol import Amplitudes


Line = TypeVar('Line')
Binding = TypeVar('Binding')
Start = TypeVar('Start')
NeutralPionDecay = (NeutralPionTransition[Line, Binding, Start] | NeutralPionTwoPhotonTransition[Line, Binding, Start]
                    | NeutralPionDalitzTransition[Line, Binding, Start] | NeutralPionDoubleDalitzTransition[Line, Binding, Start])

# Midpoint of Lean's kaonPlus_value. The neutral-pion mass uses the
# existing timer's midpoint of pion0_value.
_KAON_MASS_ELECTRON_UNITS = 966.5
_KAON_MASS_MEV = _KAON_MASS_ELECTRON_UNITS * ELECTRON_MASS_MEV
_Z = (NEUTRAL_PION_MASS_MEV / _KAON_MASS_MEV)**2
KAON_L3_PHASE_SPACE = (1 - 8 * _Z + 8 * _Z**3 - _Z**4 - 12 * _Z**2 * log(_Z)) / 4

# KaonSemileptonic.kaonL3Width uses raw V_us, the isospin factor 1/2,
# and unit form factor in the massless charged-lepton limit.
_KAON_L3_RATE_FACTOR = (
    LEAN_FERMI_ELECTRON_UNITS**2 * float(abs(ckm_matrix()[0, 1])**2) * _KAON_MASS_ELECTRON_UNITS**5
    / (384 * pi**3 * LEAN_ELECTRON_TIME_SECONDS)
)
KAON_L3_RATE_PER_SECOND = _KAON_L3_RATE_FACTOR * KAON_L3_PHASE_SPACE
KAON_ELECTRON_L3_RATE_PER_SECOND = KAON_L3_RATE_PER_SECOND
KAON_MUON_L3_RATE_PER_SECOND = KAON_L3_RATE_PER_SECOND


class KaonSemileptonicDecayChain(NamedTuple, Generic[Line, Binding, Start]):
    kaon_refresh: int
    prompt_positron: LightProduct[Start]
    prompt_neutrino: LightProduct[Start]
    pion_decay: NeutralPionDecay[Line, Binding, Start]
    kaon_parent_exit: BoundChargedKaon[Line, Binding]
    kaon_outgoing_record: int
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]

    @property
    def pion_refresh(self) -> int:
        return self.kaon_refresh + self.pion_decay.refresh


def sample_kaon_l3_refresh(rng: Random, *, refresh_seconds: float) -> int:
    """Sample the kaon clock with only its electron semileptonic exit enabled."""
    refresh = sample_decay_refresh(rng, rate_per_second=KAON_ELECTRON_L3_RATE_PER_SECOND, refresh_seconds=refresh_seconds)
    assert refresh is not None
    return refresh


sample_kaon_electron_l3_refresh = sample_kaon_l3_refresh


def sample_kaon_muon_l3_refresh(rng: Random, *, refresh_seconds: float) -> int:
    """Sample the kaon clock with only its muon semileptonic exit enabled."""
    refresh = sample_decay_refresh(rng, rate_per_second=KAON_MUON_L3_RATE_PER_SECOND, refresh_seconds=refresh_seconds)
    assert refresh is not None
    return refresh


def sample_timed_kaon_semileptonic_chain(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, neutral_pion_start: NeutralPionState[Line, Binding],
    positron_start: Start, electron_neutrino_start: Start,
    pion_electron_start: Start, pion_positron_start: Start, pion_photon_starts: tuple[Start, Start],
    kaon_scale: int, pion_scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0, handoff_refresh: int | None = None,
    pion_dalitz_starts: DalitzStarts[Start] = DalitzStarts(),
) -> KaonSemileptonicDecayChain[Line, Binding, Start]:
    """Hand off the supplied daughter, then start the neutral-pion timer."""
    refresh = sample_kaon_l3_refresh(rng, refresh_seconds=refresh_seconds) if handoff_refresh is None else handoff_refresh
    handoff = charged_kaon_semileptonic_transition(
        kaon, amplitudes, fine_word, records, refresh=refresh, neutral_pion_start=neutral_pion_start,
        positron_start=positron_start, electron_neutrino_start=electron_neutrino_start, scale=kaon_scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    crossing = handoff.crossing
    pion_decay = sample_timed_neutral_pion_decay(
        handoff.neutral_pion.start, crossing.amplitudes, crossing.coarse_word, crossing.records,
        rng=rng, refresh_seconds=refresh_seconds, electron_start=pion_electron_start,
        positron_start=pion_positron_start, photon_starts=pion_photon_starts, dalitz_starts=pion_dalitz_starts, scale=pion_scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    return KaonSemileptonicDecayChain(
        handoff.refresh, handoff.positron, handoff.electron_neutrino, pion_decay, handoff.parent_exit,
        crossing.outgoing_record, handoff.amplitude_modes, handoff.retained_modes,
    )


def undo_kaon_semileptonic_chain(
    chain: KaonSemileptonicDecayChain[Line, Binding, Start], *, kaon_scale: int, pion_scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> tuple[BoundChargedKaon[Line, Binding], dict[int, dict[Carrier, complex]], int, tuple[int, ...],
           NeutralPionState[Line, Binding], Start, Start]:
    """Recover the complete pion handoff before undoing the kaon crossing."""
    pion, amplitudes, coarse_word, records = undo_neutral_pion_transition(
        chain.pion_decay, scale=pion_scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    crossing = InterfaceCrossing(amplitudes, coarse_word, chain.kaon_outgoing_record, records)
    handoff = ChargedKaonSemileptonicTransition(
        chain.kaon_refresh, LightProduct('neutral pion', 0, pion), chain.prompt_positron, chain.prompt_neutrino,
        crossing, chain.kaon_parent_exit, chain.amplitude_modes, chain.retained_modes,
    )
    restored = undo_charged_kaon_transition(
        handoff, scale=kaon_scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    return *restored, pion, chain.prompt_positron.start, chain.prompt_neutrino.start


class KaonSemileptonicMuonDecayChain(NamedTuple, Generic[Line, Binding, Start]):
    kaon_refresh: int
    prompt_neutrino: LightProduct[Start]
    pion_decay: NeutralPionDecay[Line, Binding, Start]
    muon_decay: TimedPositiveMuonDecay
    kaon_parent_exit: BoundChargedKaon[Line, Binding]
    kaon_outgoing_record: int
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]

    @property
    def pion_refresh(self) -> int:
        return self.kaon_refresh + self.pion_decay.refresh

    @property
    def muon_refresh(self) -> int:
        return self.kaon_refresh + self.muon_decay.refresh


def sample_timed_kaon_semileptonic_muon_chain(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, neutral_pion_start: NeutralPionState[Line, Binding],
    positive_muon_spinor: Spinor, muon_neutrino_start: Start,
    pion_electron_start: Start, pion_positron_start: Start, pion_photon_starts: tuple[Start, Start],
    kaon_scale: int, pion_scale: int, muon_scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0, handoff_refresh: int | None = None,
    pion_dalitz_starts: DalitzStarts[Start] = DalitzStarts(),
) -> KaonSemileptonicMuonDecayChain[Line, Binding, Start]:
    """Start both daughter rest-frame clocks at the kaon handoff."""
    refresh = sample_kaon_muon_l3_refresh(rng, refresh_seconds=refresh_seconds) if handoff_refresh is None else handoff_refresh
    handoff = charged_kaon_semileptonic_muon_transition(
        kaon, amplitudes, fine_word, records, refresh=refresh, neutral_pion_start=neutral_pion_start,
        positive_muon_spinor=positive_muon_spinor, muon_neutrino_start=muon_neutrino_start, scale=kaon_scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    crossing = handoff.crossing
    # Split the boundary state: the pion carries the packet, and the muon
    # carries the translated word and FIFO. Each daughter has its own exits.
    pion_decay = sample_timed_neutral_pion_decay(
        handoff.neutral_pion.start, crossing.amplitudes, 0, (), rng=rng, refresh_seconds=refresh_seconds,
        electron_start=pion_electron_start, positron_start=pion_positron_start,
        photon_starts=pion_photon_starts, dalitz_starts=pion_dalitz_starts,
        scale=pion_scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    muon_decay = sample_timed_positive_muon_decay_event(
        handoff.positive_muon.start, crossing.coarse_word, crossing.records, rng=rng, scale=muon_scale,
        refresh_seconds=refresh_seconds,
    )
    return KaonSemileptonicMuonDecayChain(
        handoff.refresh, handoff.muon_neutrino, pion_decay, muon_decay, handoff.parent_exit,
        crossing.outgoing_record, handoff.amplitude_modes, handoff.retained_modes,
    )


def undo_kaon_semileptonic_muon_chain(
    chain: KaonSemileptonicMuonDecayChain[Line, Binding, Start], *, kaon_scale: int, pion_scale: int, muon_scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> tuple[BoundChargedKaon[Line, Binding], dict[int, dict[Carrier, complex]], int, tuple[int, ...],
           NeutralPionState[Line, Binding], Spinor, Start]:
    """Recover both daughter inputs and reassemble the kaon crossing."""
    pion, amplitudes, pion_word, pion_records = undo_neutral_pion_transition(
        chain.pion_decay, scale=pion_scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    if pion_word != 0 or pion_records:
        raise ValueError('The pion branch must restore its initial empty latency record.')
    spinor, coarse_word, records = undo_muon_decay(chain.muon_decay.event.decay, scale=muon_scale)
    crossing = InterfaceCrossing(amplitudes, coarse_word, chain.kaon_outgoing_record, records)
    handoff = ChargedKaonSemileptonicMuonTransition(
        chain.kaon_refresh, LightProduct('neutral pion', 0, pion), LightProduct('positive muon', 1, spinor),
        chain.prompt_neutrino, crossing, chain.kaon_parent_exit, chain.amplitude_modes, chain.retained_modes,
    )
    restored = undo_charged_kaon_transition(
        handoff, scale=kaon_scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    return *restored, pion, spinor, chain.prompt_neutrino.start
