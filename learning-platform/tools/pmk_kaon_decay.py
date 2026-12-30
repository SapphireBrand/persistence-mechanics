"""Charged-kaon handoffs and a clock conditional on the available partial widths."""

from collections.abc import Mapping
from math import isfinite
from random import Random
from typing import Generic, Literal, NamedTuple, TypeVar

from pmk_kaon_muon_chain import KAON_MUON_RATE_PER_SECOND, KaonMuonDecayChain, sample_timed_kaon_muon_chain, undo_kaon_muon_chain
from pmk_kaon_semileptonic_chain import (
    KAON_ELECTRON_L3_RATE_PER_SECOND, KAON_MUON_L3_RATE_PER_SECOND,
    KaonSemileptonicDecayChain, KaonSemileptonicMuonDecayChain,
    sample_timed_kaon_semileptonic_chain, sample_timed_kaon_semileptonic_muon_chain,
    undo_kaon_semileptonic_chain, undo_kaon_semileptonic_muon_chain,
)
from pmk_kaon_three_pion_chain import (
    KaonMixedThreePionDecayChain, KaonThreePionDecayChain, PionLeptonStarts,
    sample_timed_kaon_mixed_three_pion_chain, sample_timed_kaon_three_pion_chain,
    undo_kaon_mixed_three_pion_chain, undo_kaon_three_pion_chain,
)
from pmk_kaon_transition import BoundChargedKaon, ChargedKaonTransition, charged_kaon_transition, undo_charged_kaon_transition
from pmk_kaon_two_pion_chain import (
    KaonTwoPionDecayChain, sample_timed_kaon_two_pion_chain, undo_kaon_two_pion_chain,
)
from pmk_muon_decay import Spinor
from pmk_muon_decay_timing import sample_decay_refresh
from pmk_pion_transition import ChargedPionState, DalitzStarts, NeutralPionState
from pmk_walk_reference_protocol import Amplitudes


Line = TypeVar('Line')
Binding = TypeVar('Binding')
Start = TypeVar('Start')
KaonChannel = Literal['electron', 'muon', 'semileptonic_electron', 'semileptonic_muon',
                      'two_pion', 'three_pion', 'mixed_three_pion']
_CHANNELS: tuple[KaonChannel, ...] = ('electron', 'muon', 'semileptonic_electron', 'semileptonic_muon',
                                      'two_pion', 'three_pion', 'mixed_three_pion')
KaonDecay = (ChargedKaonTransition[Line, Binding, Start] | KaonMuonDecayChain[Line, Binding, Start]
             | KaonSemileptonicDecayChain[Line, Binding, Start] | KaonSemileptonicMuonDecayChain[Line, Binding, Start]
             | KaonTwoPionDecayChain[Line, Binding, Start] | KaonThreePionDecayChain[Line, Binding, Start]
             | KaonMixedThreePionDecayChain[Line, Binding, Start])


class KaonPartialRates(NamedTuple):
    electron: float
    muon: float
    semileptonic_electron: float
    semileptonic_muon: float
    two_pion: float
    three_pion: float
    mixed_three_pion: float = 0.0

    @property
    def total_per_second(self) -> float:
        total = sum(self)
        if any(not isfinite(rate) or rate < 0 for rate in self) or not isfinite(total) or total <= 0:
            raise ValueError('Supply finite nonnegative partial rates with a finite positive sum.')
        return total

    @property
    def partial_lifetime_seconds(self) -> float:
        """Return the inverse of the sum of the supplied partial rates."""
        return 1 / self.total_per_second

    def branching_fractions(self) -> dict[KaonChannel, float]:
        """Fractions conditional on the supplied partial rates."""
        total = self.total_per_second
        return {channel: rate / total for channel, rate in zip(_CHANNELS, self, strict=True)}


# ParticleChannels supplies three widths. Two- and three-pion widths are
# blocked, and the rate table gives no direct electronic or mixed-pion width.
# Zero entries disable sampling of these exits. The full Lean lifetime is open.
KAON_DECAY_RATES = KaonPartialRates(
    0, KAON_MUON_RATE_PER_SECOND, KAON_ELECTRON_L3_RATE_PER_SECOND,
    KAON_MUON_L3_RATE_PER_SECOND, 0, 0, 0,
)


class KaonDecaySelection(NamedTuple):
    refresh: int
    channel: KaonChannel


class KaonDaughterStarts(NamedTuple, Generic[Line, Binding, Start]):
    """Supplied templates, with an optional distinct template for the second neutral pion."""

    prompt_positron: Start
    prompt_electron_neutrino: Start
    prompt_positive_muon: Spinor
    prompt_muon_neutrino: Start
    neutral_pion: NeutralPionState[Line, Binding]
    positive_pions: tuple[ChargedPionState[Binding], ChargedPionState[Binding]]
    negative_pion: ChargedPionState[Binding]
    charged_pion_products: tuple[PionLeptonStarts[Start], PionLeptonStarts[Start], PionLeptonStarts[Start]]
    neutral_pion_electron: Start
    neutral_pion_positron: Start
    neutral_pion_photons: tuple[Start, Start]
    second_neutral_pion_photons: tuple[Start, Start]
    second_neutral_pion: NeutralPionState[Line, Binding] | None = None
    neutral_pion_dalitz: DalitzStarts[Start] = DalitzStarts()
    second_neutral_pion_dalitz: DalitzStarts[Start] = DalitzStarts()


def sample_kaon_decay_selection(
    rng: Random, *, refresh_seconds: float, rates: KaonPartialRates = KAON_DECAY_RATES,
) -> KaonDecaySelection:
    """Sample a refresh and channel conditional on the supplied partial widths."""
    total = rates.total_per_second
    refresh = sample_decay_refresh(rng, rate_per_second=total, refresh_seconds=refresh_seconds)
    assert refresh is not None
    draw = rng.random() * total
    cumulative = 0.0
    for channel, rate in zip(_CHANNELS, rates, strict=True):
        cumulative += rate
        if rate > 0:
            last_enabled = channel
            if draw < cumulative:
                return KaonDecaySelection(refresh, channel)
    # A floating-point draw can round up to the full sum.
    return KaonDecaySelection(refresh, last_enabled)


def sample_timed_kaon_decay(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, starts: KaonDaughterStarts[Line, Binding, Start],
    kaon_scale: int, pion_scale: int, muon_scale: int, colour_exchange: tuple[int, int],
    phase_quarters: int = 0, rates: KaonPartialRates = KAON_DECAY_RATES,
) -> KaonDecay[Line, Binding, Start]:
    """Start the selected handoff at the shared kaon refresh, then run its daughter clocks."""
    refresh, channel = sample_kaon_decay_selection(rng, refresh_seconds=refresh_seconds, rates=rates)
    incoming = kaon, amplitudes, fine_word, records
    route = {'colour_exchange': colour_exchange, 'phase_quarters': phase_quarters}
    if channel == 'electron':
        return charged_kaon_transition(
            *incoming, refresh=refresh, positron_start=starts.prompt_positron,
            electron_neutrino_start=starts.prompt_electron_neutrino, scale=kaon_scale, **route,
        )
    timing = {'rng': rng, 'refresh_seconds': refresh_seconds, 'kaon_scale': kaon_scale, 'handoff_refresh': refresh}
    muon = {'positive_muon_spinor': starts.prompt_positive_muon,
            'muon_neutrino_start': starts.prompt_muon_neutrino, 'muon_scale': muon_scale}
    if channel == 'muon':
        return sample_timed_kaon_muon_chain(*incoming, **timing, **muon, **route)
    if channel == 'three_pion':
        return sample_timed_kaon_three_pion_chain(
            *incoming, positive_pion_starts=starts.positive_pions, negative_pion_start=starts.negative_pion,
            product_starts=starts.charged_pion_products, pion_scale=pion_scale, **timing, **route,
        )
    if channel == 'mixed_three_pion':
        second = starts.neutral_pion if starts.second_neutral_pion is None else starts.second_neutral_pion
        return sample_timed_kaon_mixed_three_pion_chain(
            *incoming, positive_pion_start=starts.positive_pions[0], neutral_pion_starts=(starts.neutral_pion, second),
            charged_product_starts=starts.charged_pion_products[0],
            neutral_electron_start=starts.neutral_pion_electron, neutral_positron_start=starts.neutral_pion_positron,
            neutral_photon_starts=(starts.neutral_pion_photons, starts.second_neutral_pion_photons),
            neutral_dalitz_starts=(starts.neutral_pion_dalitz, starts.second_neutral_pion_dalitz),
            pion_scale=pion_scale, **timing, **route,
        )
    if channel == 'two_pion':
        charged = starts.charged_pion_products[0]
        return sample_timed_kaon_two_pion_chain(
            *incoming, charged_pion_start=starts.positive_pions[0], neutral_pion_start=starts.neutral_pion,
            positron_start=charged.electron_branch_lepton, electron_neutrino_start=charged.electron_branch_neutrino,
            positive_muon_start=charged.muon_branch_lepton, muon_neutrino_start=charged.muon_branch_neutrino,
            neutral_electron_start=starts.neutral_pion_electron,
            neutral_positron_start=starts.neutral_pion_positron, neutral_photon_starts=starts.neutral_pion_photons,
            neutral_dalitz_starts=starts.neutral_pion_dalitz, charged_pion_scale=pion_scale,
            neutral_pion_scale=pion_scale, **timing, **route,
        )
    pion = {'neutral_pion_start': starts.neutral_pion,
            'pion_electron_start': starts.neutral_pion_electron, 'pion_positron_start': starts.neutral_pion_positron,
            'pion_photon_starts': starts.neutral_pion_photons, 'pion_dalitz_starts': starts.neutral_pion_dalitz,
            'pion_scale': pion_scale}
    if channel == 'semileptonic_muon':
        return sample_timed_kaon_semileptonic_muon_chain(*incoming, **timing, **pion, **muon, **route)
    return sample_timed_kaon_semileptonic_chain(
        *incoming, positron_start=starts.prompt_positron, electron_neutrino_start=starts.prompt_electron_neutrino,
        **timing, **pion, **route,
    )


def undo_kaon_decay(
    decay: KaonDecay[Line, Binding, Start], *, kaon_scale: int, pion_scale: int, muon_scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> tuple[object, ...]:
    """Return the restored kaon, packet, word and FIFO, followed by any recovered daughter starts."""
    route = {'colour_exchange': colour_exchange, 'phase_quarters': phase_quarters}
    if isinstance(decay, ChargedKaonTransition):
        return undo_charged_kaon_transition(decay, scale=kaon_scale, **route)
    if isinstance(decay, KaonMuonDecayChain):
        return undo_kaon_muon_chain(decay, kaon_scale=kaon_scale, muon_scale=muon_scale, **route)
    if isinstance(decay, KaonSemileptonicDecayChain):
        return undo_kaon_semileptonic_chain(decay, kaon_scale=kaon_scale, pion_scale=pion_scale, **route)
    if isinstance(decay, KaonSemileptonicMuonDecayChain):
        return undo_kaon_semileptonic_muon_chain(
            decay, kaon_scale=kaon_scale, pion_scale=pion_scale, muon_scale=muon_scale, **route,
        )
    if isinstance(decay, KaonTwoPionDecayChain):
        return undo_kaon_two_pion_chain(decay, kaon_scale=kaon_scale, charged_pion_scale=pion_scale,
                                      neutral_pion_scale=pion_scale, **route)
    if isinstance(decay, KaonMixedThreePionDecayChain):
        return undo_kaon_mixed_three_pion_chain(decay, kaon_scale=kaon_scale, pion_scale=pion_scale, **route)
    return undo_kaon_three_pion_chain(decay, kaon_scale=kaon_scale, pion_scale=pion_scale, **route)
