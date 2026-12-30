"""Reversible K+ to pi+ pi0 prototype with an external partial rate.

Lean allows the channel but leaves the bound-state matrix element open.
Both pion clocks start at the kaon handoff, with one supplied refresh
duration in the respective parent rest frames.
"""

from collections.abc import Mapping
from random import Random
from typing import Generic, NamedTuple, TypeVar

from pmk_actual_root_repair import Carrier
from pmk_interface_crossing import InterfaceCrossing
from pmk_kaon_semileptonic_chain import NeutralPionDecay
from pmk_kaon_transition import (
    BoundChargedKaon, ChargedKaonTwoPionTransition, charged_kaon_two_pion_transition, undo_charged_kaon_transition,
)
from pmk_meson_handoff import LightProduct
from pmk_meson_loop import JointMode
from pmk_muon_decay_timing import sample_decay_refresh
from pmk_pion_transition import (
    DalitzStarts,
    ChargedPionMuonTransition, ChargedPionState, ChargedPionTransition, NeutralPionState,
    sample_timed_charged_pion_decay, sample_timed_neutral_pion_decay, undo_charged_pion_transition,
    undo_neutral_pion_transition,
)
from pmk_walk_reference_protocol import Amplitudes


Line = TypeVar('Line')
Binding = TypeVar('Binding')
Start = TypeVar('Start')

class KaonTwoPionDecayChain(NamedTuple, Generic[Line, Binding, Start]):
    kaon_refresh: int
    charged_decay: ChargedPionTransition[Binding, Start] | ChargedPionMuonTransition[Binding, Start]
    neutral_decay: NeutralPionDecay[Line, Binding, Start]
    kaon_parent_exit: BoundChargedKaon[Line, Binding]
    kaon_outgoing_record: int
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]

    @property
    def charged_pion_refresh(self) -> int:
        return self.kaon_refresh + self.charged_decay.refresh

    @property
    def neutral_pion_refresh(self) -> int:
        return self.kaon_refresh + self.neutral_decay.refresh


def sample_kaon_two_pion_refresh(
    rng: Random, *, refresh_seconds: float, rate_per_second: float | None = None,
) -> int:
    """Sample the kaon with only the supplied two-pion partial rate enabled."""
    if rate_per_second is None:
        raise ValueError('Lean supplies no partial width for this handoff. Supply a rate or handoff refresh.')
    refresh = sample_decay_refresh(rng, rate_per_second=rate_per_second, refresh_seconds=refresh_seconds)
    if refresh is None:
        raise ValueError('The two-pion partial rate must be positive.')
    return refresh


def sample_timed_kaon_two_pion_chain(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, charged_pion_start: ChargedPionState[Binding],
    neutral_pion_start: NeutralPionState[Line, Binding], positron_start: Start, electron_neutrino_start: Start,
    positive_muon_start: Start, muon_neutrino_start: Start,
    neutral_electron_start: Start, neutral_positron_start: Start, neutral_photon_starts: tuple[Start, Start],
    kaon_scale: int, charged_pion_scale: int,
    neutral_pion_scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
    rate_per_second: float | None = None,
    handoff_refresh: int | None = None, neutral_dalitz_starts: DalitzStarts[Start] = DalitzStarts(),
) -> KaonTwoPionDecayChain[Line, Binding, Start]:
    """Run the two existing pion timers from one kaon handoff."""
    refresh = handoff_refresh
    if refresh is None:
        refresh = sample_kaon_two_pion_refresh(rng, refresh_seconds=refresh_seconds, rate_per_second=rate_per_second)
    handoff = charged_kaon_two_pion_transition(
        kaon, amplitudes, fine_word, records, refresh=refresh, charged_pion_start=charged_pion_start,
        neutral_pion_start=neutral_pion_start, scale=kaon_scale, colour_exchange=colour_exchange,
        phase_quarters=phase_quarters,
    )
    crossing = handoff.crossing
    # Split the kaon boundary state between the daughters. The charged
    # branch carries the word and FIFO, and the neutral branch the packet.
    charged_decay = sample_timed_charged_pion_decay(
        handoff.charged_pion.start, {0: {}, 1: {}}, crossing.coarse_word, crossing.records,
        rng=rng, refresh_seconds=refresh_seconds, positron_start=positron_start,
        electron_neutrino_start=electron_neutrino_start, positive_muon_start=positive_muon_start,
        muon_neutrino_start=muon_neutrino_start, scale=charged_pion_scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    neutral_decay = sample_timed_neutral_pion_decay(
        handoff.neutral_pion.start, crossing.amplitudes, 0, (), rng=rng, refresh_seconds=refresh_seconds,
        electron_start=neutral_electron_start, positron_start=neutral_positron_start,
        photon_starts=neutral_photon_starts, dalitz_starts=neutral_dalitz_starts,
        scale=neutral_pion_scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    return KaonTwoPionDecayChain(
        handoff.refresh, charged_decay, neutral_decay, handoff.parent_exit, crossing.outgoing_record,
        handoff.amplitude_modes, handoff.retained_modes,
    )


def undo_kaon_two_pion_chain(
    chain: KaonTwoPionDecayChain[Line, Binding, Start], *, kaon_scale: int, charged_pion_scale: int,
    neutral_pion_scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> tuple[BoundChargedKaon[Line, Binding], dict[int, dict[Carrier, complex]], int, tuple[int, ...],
           ChargedPionState[Binding], NeutralPionState[Line, Binding]]:
    """Undo both pion handoffs and combine their exits to reconstruct the kaon handoff."""
    charged, charged_packet, coarse_word, records = undo_charged_pion_transition(
        chain.charged_decay, scale=charged_pion_scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    neutral, amplitudes, neutral_word, neutral_records = undo_neutral_pion_transition(
        chain.neutral_decay, scale=neutral_pion_scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    if charged_packet != {0: {}, 1: {}} or neutral_word != 0 or neutral_records:
        raise ValueError('The daughter branches must recover their unused boundary inputs empty.')
    crossing = InterfaceCrossing(amplitudes, coarse_word, chain.kaon_outgoing_record, records)
    handoff = ChargedKaonTwoPionTransition(
        chain.kaon_refresh, LightProduct('positive pion', 1, charged), LightProduct('neutral pion', 0, neutral),
        crossing, chain.kaon_parent_exit, chain.amplitude_modes, chain.retained_modes,
    )
    restored = undo_charged_kaon_transition(
        handoff, scale=kaon_scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    return *restored, charged, neutral
