"""Reversible K+ to mu+ decay chain using the Lean muonic partial rate."""

from collections.abc import Mapping
from random import Random
from typing import Generic, NamedTuple, TypeVar, cast

from pmk_actual_root_repair import Carrier
from pmk_charged_pion_timing import CHARGED_PION_RATES
from pmk_interface_crossing import InterfaceCrossing
from pmk_kaon_transition import BoundChargedKaon, ChargedKaonMuonTransition, charged_kaon_muon_transition, undo_charged_kaon_transition
from pmk_meson_handoff import LightProduct
from pmk_meson_loop import JointMode
from pmk_muon_decay import PositiveMuonDecayEvent, Spinor, undo_muon_decay
from pmk_muon_decay_timing import sample_decay_refresh, sample_timed_positive_muon_decay_event
from pmk_walk_reference_protocol import Amplitudes


Line = TypeVar('Line')
Binding = TypeVar('Binding')
Start = TypeVar('Start')

# ChargedCurrentRate.kaonPionRatioRadiative_bounds gives the ratio of
# inclusive muonic widths. The common dressing cancels in that ratio.
KAON_MUON_RATE_PER_SECOND = CHARGED_PION_RATES.muon_per_second * 1.309979


class KaonMuonDecayChain(NamedTuple, Generic[Line, Binding, Start]):
    kaon_refresh: int
    muon_wait_refreshes: int
    prompt_neutrino: LightProduct[Start]
    muon_decay: PositiveMuonDecayEvent
    kaon_parent_exit: BoundChargedKaon[Line, Binding]
    kaon_boundary_amplitudes: dict[int, dict[Carrier, complex]]
    kaon_outgoing_record: int
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]

    @property
    def muon_refresh(self) -> int:
        return self.kaon_refresh + self.muon_wait_refreshes


def sample_kaon_muon_refresh(rng: Random, *, refresh_seconds: float) -> int:
    """Sample the kaon clock with only the muonic channel enabled."""
    refresh = sample_decay_refresh(rng, rate_per_second=KAON_MUON_RATE_PER_SECOND, refresh_seconds=refresh_seconds)
    assert refresh is not None
    return refresh


def continue_kaon_muon_chain(
    handoff: ChargedKaonMuonTransition[Line, Binding, Spinor | Start], *, rng: Random, refresh_seconds: float,
    muon_scale: int,
) -> KaonMuonDecayChain[Line, Binding, Start]:
    """Start the daughter timer from the kaon handoff's spinor, word and FIFO."""
    crossing = handoff.crossing
    spinor = cast(Spinor, handoff.positive_muon.start)
    wait, event = sample_timed_positive_muon_decay_event(
        spinor, crossing.coarse_word, crossing.records, rng=rng, scale=muon_scale, refresh_seconds=refresh_seconds,
    )
    return KaonMuonDecayChain(
        handoff.refresh, wait, cast(LightProduct[Start], handoff.muon_neutrino), event, handoff.parent_exit,
        crossing.amplitudes, crossing.outgoing_record, handoff.amplitude_modes, handoff.retained_modes,
    )


def sample_timed_kaon_muon_chain(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, positive_muon_spinor: Spinor, muon_neutrino_start: Start,
    kaon_scale: int, muon_scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
    handoff_refresh: int | None = None,
) -> KaonMuonDecayChain[Line, Binding, Start]:
    """Run the muonic partial-rate clock and then the daughter's rest-frame clock."""
    refresh = sample_kaon_muon_refresh(rng, refresh_seconds=refresh_seconds) if handoff_refresh is None else handoff_refresh
    handoff = charged_kaon_muon_transition(
        kaon, amplitudes, fine_word, records, refresh=refresh, positive_muon_start=positive_muon_spinor,
        muon_neutrino_start=muon_neutrino_start, scale=kaon_scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    return continue_kaon_muon_chain(handoff, rng=rng, refresh_seconds=refresh_seconds, muon_scale=muon_scale)


def undo_kaon_muon_chain(
    chain: KaonMuonDecayChain[Line, Binding, Start], *, kaon_scale: int, muon_scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> tuple[BoundChargedKaon[Line, Binding], dict[int, dict[Carrier, complex]], int, tuple[int, ...], Spinor, Start]:
    """Undo the muon crossing and use its recovered word and FIFO to undo the kaon."""
    spinor, coarse_word, records = undo_muon_decay(chain.muon_decay.decay, scale=muon_scale)
    crossing = InterfaceCrossing(chain.kaon_boundary_amplitudes, coarse_word, chain.kaon_outgoing_record, records)
    handoff = ChargedKaonMuonTransition(
        chain.kaon_refresh, LightProduct('positive muon', 1, spinor), chain.prompt_neutrino,
        crossing, chain.kaon_parent_exit, chain.amplitude_modes, chain.retained_modes,
    )
    restored = undo_charged_kaon_transition(
        handoff, scale=kaon_scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    return *restored, spinor, chain.prompt_neutrino.start
