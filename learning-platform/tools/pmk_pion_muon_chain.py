"""Reversible charged-pion to positive-muon decay chain.

Both draws use the supplied refresh duration in each parent's rest frame.
The daughter spinor and the first crossing's word and FIFO feed the second
crossing. The chain clock adds the two proper-time refresh counts.
"""

from collections.abc import Mapping
from random import Random
from typing import Generic, NamedTuple, TypeVar, cast

from pmk_actual_root_repair import Carrier
from pmk_charged_pion_timing import sample_charged_pion_decay_refresh
from pmk_interface_crossing import InterfaceCrossing
from pmk_meson_handoff import LightProduct
from pmk_muon_decay import PositiveMuonDecayEvent, Spinor, undo_muon_decay
from pmk_muon_decay_timing import sample_timed_positive_muon_decay_event
from pmk_pion_transition import ChargedPionMuonTransition, ChargedPionState, charged_pion_muon_transition, undo_charged_pion_transition
from pmk_walk_reference_protocol import Amplitudes


Binding = TypeVar('Binding')
Start = TypeVar('Start')


class PionMuonDecayChain(NamedTuple, Generic[Binding, Start]):
    pion_refresh: int
    muon_wait_refreshes: int
    prompt_neutrino: LightProduct[Start]
    muon_decay: PositiveMuonDecayEvent
    pion_parent_exit: ChargedPionState[Binding]
    pion_boundary_amplitudes: dict[int, dict[Carrier, complex]]
    pion_outgoing_record: int

    @property
    def muon_refresh(self) -> int:
        return self.pion_refresh + self.muon_wait_refreshes


def continue_pion_muon_chain(
    handoff: ChargedPionMuonTransition[Binding, Spinor | Start], *, rng: Random, refresh_seconds: float, muon_scale: int,
) -> PionMuonDecayChain[Binding, Start]:
    """Start the rest-frame muon timer at a previously selected pion handoff."""
    crossing = handoff.crossing
    spinor = cast(Spinor, handoff.positive_muon.start)
    wait, event = sample_timed_positive_muon_decay_event(
        spinor, crossing.coarse_word, crossing.records, rng=rng, scale=muon_scale, refresh_seconds=refresh_seconds,
    )
    prompt = cast(LightProduct[Start], handoff.muon_neutrino)
    return PionMuonDecayChain(handoff.refresh, wait, prompt, event, handoff.parent_exit,
                             crossing.amplitudes, crossing.outgoing_record)


def sample_timed_pion_muon_chain(
    pion: ChargedPionState[Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, positive_muon_spinor: Spinor, muon_neutrino_start: Start,
    pion_scale: int, muon_scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> PionMuonDecayChain[Binding, Start]:
    """Run the two clocks conditional on the pion taking its muon branch."""
    refresh = sample_charged_pion_decay_refresh(rng, refresh_seconds=refresh_seconds)
    handoff = charged_pion_muon_transition(
        pion, amplitudes, fine_word, records, refresh=refresh, positive_muon_start=positive_muon_spinor,
        muon_neutrino_start=muon_neutrino_start, scale=pion_scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    return continue_pion_muon_chain(handoff, rng=rng, refresh_seconds=refresh_seconds, muon_scale=muon_scale)


def undo_pion_muon_chain(
    chain: PionMuonDecayChain[Binding, Start], *, pion_scale: int, muon_scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> tuple[ChargedPionState[Binding], dict[int, dict[Carrier, complex]], int, tuple[int, ...], Spinor, Start]:
    """Recover the intermediate muon and FIFO before reversing the pion crossing."""
    spinor, pion_coarse_word, pion_records = undo_muon_decay(chain.muon_decay.decay, scale=muon_scale)
    crossing = InterfaceCrossing(chain.pion_boundary_amplitudes, pion_coarse_word,
                                chain.pion_outgoing_record, pion_records)
    handoff = ChargedPionMuonTransition(
        chain.pion_refresh, LightProduct('positive muon', 1, spinor), chain.prompt_neutrino,
        crossing, chain.pion_parent_exit,
    )
    restored = undo_charged_pion_transition(
        handoff, scale=pion_scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    return *restored, spinor, chain.prompt_neutrino.start
