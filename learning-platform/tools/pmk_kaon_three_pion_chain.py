"""Reversible charged-kaon three-pion chains with supplied partial rates."""

from collections.abc import Mapping
from random import Random
from typing import Generic, NamedTuple, TypeVar

from pmk_actual_root_repair import Carrier
from pmk_interface_crossing import InterfaceCrossing
from pmk_kaon_semileptonic_chain import NeutralPionDecay
from pmk_kaon_transition import (
    BoundChargedKaon, ChargedKaonMixedThreePionTransition, ChargedKaonThreePionTransition,
    charged_kaon_mixed_three_pion_transition, charged_kaon_three_pion_transition, undo_charged_kaon_transition,
)
from pmk_meson_handoff import LightProduct
from pmk_meson_loop import JointMode
from pmk_muon_decay_timing import sample_decay_refresh
from pmk_pion_transition import (
    DalitzStarts,
    ChargedPionMuonTransition, ChargedPionState, ChargedPionTransition, NegativePionMuonTransition,
    NegativePionTransition, NeutralPionState, sample_timed_charged_pion_decay, sample_timed_negative_pion_decay,
    sample_timed_neutral_pion_decay, undo_charged_pion_transition, undo_neutral_pion_transition,
)
from pmk_walk_reference_protocol import Amplitudes


Line = TypeVar('Line')
Binding = TypeVar('Binding')
Start = TypeVar('Start')
PositivePionDecay = ChargedPionTransition[Binding, Start] | ChargedPionMuonTransition[Binding, Start]

class PionLeptonStarts(NamedTuple, Generic[Start]):
    electron_branch_lepton: Start
    electron_branch_neutrino: Start
    muon_branch_lepton: Start
    muon_branch_neutrino: Start


class KaonThreePionDecayChain(NamedTuple, Generic[Line, Binding, Start]):
    kaon_refresh: int
    first_positive_decay: PositivePionDecay[Binding, Start]
    second_positive_decay: PositivePionDecay[Binding, Start]
    negative_decay: NegativePionTransition[Binding, Start] | NegativePionMuonTransition[Binding, Start]
    kaon_parent_exit: BoundChargedKaon[Line, Binding]
    kaon_outgoing_record: int
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]

    @property
    def pion_refreshes(self) -> tuple[int, int, int]:
        """Return the three rest-frame clock counts from the start of the chain, in handoff order."""
        return (self.kaon_refresh + self.first_positive_decay.refresh, self.kaon_refresh + self.second_positive_decay.refresh,
                self.kaon_refresh + self.negative_decay.refresh)


def sample_kaon_three_pion_refresh(
    rng: Random, *, refresh_seconds: float, rate_per_second: float | None = None,
) -> int:
    """Sample the kaon with only this three-pion partial rate enabled."""
    if rate_per_second is None:
        raise ValueError('Lean supplies no partial width for this handoff. Supply a rate or handoff refresh.')
    refresh = sample_decay_refresh(rng, rate_per_second=rate_per_second, refresh_seconds=refresh_seconds)
    if refresh is None:
        raise ValueError('The three-pion partial rate must be positive.')
    return refresh


def sample_timed_kaon_three_pion_chain(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, positive_pion_starts: tuple[ChargedPionState[Binding], ChargedPionState[Binding]],
    negative_pion_start: ChargedPionState[Binding], product_starts: tuple[PionLeptonStarts[Start], PionLeptonStarts[Start],
                                                                      PionLeptonStarts[Start]],
    kaon_scale: int, pion_scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
    rate_per_second: float | None = None,
    handoff_refresh: int | None = None,
) -> KaonThreePionDecayChain[Line, Binding, Start]:
    """Run all three charged-pion rest-frame clocks from one kaon handoff."""
    refresh = handoff_refresh
    if refresh is None:
        refresh = sample_kaon_three_pion_refresh(rng, refresh_seconds=refresh_seconds, rate_per_second=rate_per_second)
    handoff = charged_kaon_three_pion_transition(
        kaon, amplitudes, fine_word, records, refresh=refresh, positive_pion_starts=positive_pion_starts,
        negative_pion_start=negative_pion_start, scale=kaon_scale, colour_exchange=colour_exchange,
        phase_quarters=phase_quarters,
    )
    crossing = handoff.crossing
    first, second, negative = product_starts
    # Each packet endpoint and the word/FIFO travel on distinct daughter
    # lanes. The inverse can join the three without using a copy.
    first_decay = sample_timed_charged_pion_decay(
        handoff.first_positive_pion.start, {0: {}, 1: {}}, crossing.coarse_word, crossing.records,
        rng=rng, refresh_seconds=refresh_seconds, positron_start=first.electron_branch_lepton,
        electron_neutrino_start=first.electron_branch_neutrino, positive_muon_start=first.muon_branch_lepton,
        muon_neutrino_start=first.muon_branch_neutrino, scale=pion_scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    second_decay = sample_timed_charged_pion_decay(
        handoff.second_positive_pion.start, {0: crossing.amplitudes[0], 1: {}}, 0, (),
        rng=rng, refresh_seconds=refresh_seconds, positron_start=second.electron_branch_lepton,
        electron_neutrino_start=second.electron_branch_neutrino, positive_muon_start=second.muon_branch_lepton,
        muon_neutrino_start=second.muon_branch_neutrino, scale=pion_scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    negative_decay = sample_timed_negative_pion_decay(
        handoff.negative_pion.start, {0: {}, 1: crossing.amplitudes[1]}, 0, (),
        rng=rng, refresh_seconds=refresh_seconds, electron_start=negative.electron_branch_lepton,
        electron_antineutrino_start=negative.electron_branch_neutrino, negative_muon_start=negative.muon_branch_lepton,
        muon_antineutrino_start=negative.muon_branch_neutrino, scale=pion_scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    return KaonThreePionDecayChain(
        handoff.refresh, first_decay, second_decay, negative_decay, handoff.parent_exit,
        crossing.outgoing_record, handoff.amplitude_modes, handoff.retained_modes,
    )


def undo_kaon_three_pion_chain(
    chain: KaonThreePionDecayChain[Line, Binding, Start], *, kaon_scale: int, pion_scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> tuple[BoundChargedKaon[Line, Binding], dict[int, dict[Carrier, complex]], int, tuple[int, ...],
           tuple[ChargedPionState[Binding], ChargedPionState[Binding]], ChargedPionState[Binding]]:
    """Reverse the three pion handoffs and reassemble the kaon crossing."""
    settings = {'scale': pion_scale, 'colour_exchange': colour_exchange, 'phase_quarters': phase_quarters}
    first, first_packet, coarse_word, records = undo_charged_pion_transition(chain.first_positive_decay, **settings)
    second, second_packet, second_word, second_records = undo_charged_pion_transition(chain.second_positive_decay, **settings)
    negative, negative_packet, negative_word, negative_records = undo_charged_pion_transition(chain.negative_decay, **settings)
    if (first_packet != {0: {}, 1: {}} or second_packet[1] or negative_packet[0]
            or second_word or second_records or negative_word or negative_records):
        raise ValueError('The daughter branches must recover their unused boundary inputs empty.')
    crossing = InterfaceCrossing({0: second_packet[0], 1: negative_packet[1]}, coarse_word, chain.kaon_outgoing_record, records)
    handoff = ChargedKaonThreePionTransition(
        chain.kaon_refresh, LightProduct('positive pion', 1, first), LightProduct('positive pion', 1, second),
        LightProduct('negative pion', -1, negative), crossing, chain.kaon_parent_exit, chain.amplitude_modes, chain.retained_modes,
    )
    restored = undo_charged_kaon_transition(
        handoff, scale=kaon_scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    return *restored, (first, second), negative


class KaonMixedThreePionDecayChain(NamedTuple, Generic[Line, Binding, Start]):
    kaon_refresh: int
    charged_decay: PositivePionDecay[Binding, Start]
    first_neutral_decay: NeutralPionDecay[Line, Binding, Start]
    second_neutral_decay: NeutralPionDecay[Line, Binding, Start]
    kaon_parent_exit: BoundChargedKaon[Line, Binding]
    kaon_outgoing_record: int
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]

    @property
    def pion_refreshes(self) -> tuple[int, int, int]:
        return (self.kaon_refresh + self.charged_decay.refresh, self.kaon_refresh + self.first_neutral_decay.refresh,
                self.kaon_refresh + self.second_neutral_decay.refresh)


def sample_timed_kaon_mixed_three_pion_chain(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, positive_pion_start: ChargedPionState[Binding],
    neutral_pion_starts: tuple[NeutralPionState[Line, Binding], NeutralPionState[Line, Binding]],
    charged_product_starts: PionLeptonStarts[Start],
    neutral_electron_start: Start, neutral_positron_start: Start,
    neutral_photon_starts: tuple[tuple[Start, Start], tuple[Start, Start]], kaon_scale: int, pion_scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
    rate_per_second: float | None = None, handoff_refresh: int | None = None,
    neutral_dalitz_starts: tuple[DalitzStarts[Start], DalitzStarts[Start]] = (DalitzStarts(), DalitzStarts()),
) -> KaonMixedThreePionDecayChain[Line, Binding, Start]:
    """Run one charged and two neutral pion clocks from the same kaon refresh."""
    refresh = handoff_refresh
    if refresh is None:
        refresh = sample_kaon_three_pion_refresh(rng, refresh_seconds=refresh_seconds, rate_per_second=rate_per_second)
    route = {'colour_exchange': colour_exchange, 'phase_quarters': phase_quarters}
    handoff = charged_kaon_mixed_three_pion_transition(
        kaon, amplitudes, fine_word, records, refresh=refresh, positive_pion_start=positive_pion_start,
        neutral_pion_starts=neutral_pion_starts, scale=kaon_scale, **route,
    )
    crossing = handoff.crossing
    timing = {'rng': rng, 'refresh_seconds': refresh_seconds, 'scale': pion_scale}
    charged = sample_timed_charged_pion_decay(
        handoff.positive_pion.start, {0: {}, 1: {}}, crossing.coarse_word, crossing.records,
        positron_start=charged_product_starts.electron_branch_lepton,
        electron_neutrino_start=charged_product_starts.electron_branch_neutrino,
        positive_muon_start=charged_product_starts.muon_branch_lepton,
        muon_neutrino_start=charged_product_starts.muon_branch_neutrino, **timing, **route,
    )
    # The neutral daughters carry opposite packet endpoints. The charged
    # pion carries the word and FIFO, as in the all-charged chain.
    neutral_branches = ((handoff.first_neutral_pion, {0: crossing.amplitudes[0], 1: {}}),
                        (handoff.second_neutral_pion, {0: {}, 1: crossing.amplitudes[1]}))
    first, second = (
        sample_timed_neutral_pion_decay(
            pion.start, packet, 0, (), electron_start=neutral_electron_start,
            positron_start=neutral_positron_start, photon_starts=photon_starts, dalitz_starts=dalitz_starts, **timing, **route,
        )
        for (pion, packet), photon_starts, dalitz_starts in zip(
            neutral_branches, neutral_photon_starts, neutral_dalitz_starts, strict=True,
        )
    )
    return KaonMixedThreePionDecayChain(
        handoff.refresh, charged, first, second, handoff.parent_exit, crossing.outgoing_record,
        handoff.amplitude_modes, handoff.retained_modes,
    )


def undo_kaon_mixed_three_pion_chain(
    chain: KaonMixedThreePionDecayChain[Line, Binding, Start], *, kaon_scale: int, pion_scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> tuple[BoundChargedKaon[Line, Binding], dict[int, dict[Carrier, complex]], int, tuple[int, ...],
           ChargedPionState[Binding], tuple[NeutralPionState[Line, Binding], NeutralPionState[Line, Binding]]]:
    """Recover the two ranked neutral records and the charged record, then undo the kaon."""
    route = {'colour_exchange': colour_exchange, 'phase_quarters': phase_quarters}
    charged, charged_packet, coarse_word, records = undo_charged_pion_transition(chain.charged_decay, scale=pion_scale, **route)
    first, first_packet, first_word, first_records = undo_neutral_pion_transition(
        chain.first_neutral_decay, scale=pion_scale, **route,
    )
    second, second_packet, second_word, second_records = undo_neutral_pion_transition(
        chain.second_neutral_decay, scale=pion_scale, **route,
    )
    if (charged_packet != {0: {}, 1: {}} or first_packet[1] or second_packet[0]
            or first_word or first_records or second_word or second_records):
        raise ValueError('The pion branches must recover their unused boundary inputs empty.')
    crossing = InterfaceCrossing({0: first_packet[0], 1: second_packet[1]}, coarse_word, chain.kaon_outgoing_record, records)
    handoff = ChargedKaonMixedThreePionTransition(
        chain.kaon_refresh, LightProduct('positive pion', 1, charged), LightProduct('neutral pion', 0, first),
        LightProduct('neutral pion', 0, second), crossing, chain.kaon_parent_exit, chain.amplitude_modes, chain.retained_modes,
    )
    restored = undo_charged_kaon_transition(handoff, scale=kaon_scale, **route)
    return *restored, charged, (first, second)
