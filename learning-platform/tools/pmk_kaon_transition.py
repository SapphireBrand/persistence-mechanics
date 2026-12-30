"""Standalone charged-kaon handoffs.

Lean takes seven parent line records, a binding, and two supplied product
starts. This prototype retains the line and binding records with the routed
parent, including both ports of the charged kaon's weak interface.
"""

from collections.abc import Mapping
from typing import Generic, NamedTuple, TypeVar

from pmk_actual_root_repair import Carrier
from pmk_charged_kaon_route import ChargedKaonState, charged_kaon_route
from pmk_interface_crossing import InterfaceCrossing, undo_interface_crossing
from pmk_meson_handoff import LightProduct, Start, meson_handoff
from pmk_meson_loop import JointMode
from pmk_muon_decay import Spinor
from pmk_pion_transition import ChargedPionState, NeutralPionState
from pmk_walk_reference_protocol import Amplitudes


Line = TypeVar('Line')
Binding = TypeVar('Binding')


class BoundChargedKaon(NamedTuple, Generic[Line, Binding]):
    constituents: ChargedKaonState
    lines: tuple[Line, ...]
    binding: Binding


class ChargedKaonTransition(NamedTuple, Generic[Line, Binding, Start]):
    refresh: int
    positron: LightProduct[Start]
    electron_neutrino: LightProduct[Start]
    crossing: InterfaceCrossing
    parent_exit: BoundChargedKaon[Line, Binding]
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]


class ChargedKaonMuonTransition(NamedTuple, Generic[Line, Binding, Start]):
    refresh: int
    positive_muon: LightProduct[Start]
    muon_neutrino: LightProduct[Start]
    crossing: InterfaceCrossing
    parent_exit: BoundChargedKaon[Line, Binding]
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]


class ChargedKaonSemileptonicTransition(NamedTuple, Generic[Line, Binding, Start]):
    refresh: int
    neutral_pion: LightProduct[NeutralPionState[Line, Binding]]
    positron: LightProduct[Start]
    electron_neutrino: LightProduct[Start]
    crossing: InterfaceCrossing
    parent_exit: BoundChargedKaon[Line, Binding]
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]


class ChargedKaonSemileptonicMuonTransition(NamedTuple, Generic[Line, Binding, Start]):
    refresh: int
    neutral_pion: LightProduct[NeutralPionState[Line, Binding]]
    positive_muon: LightProduct[Spinor]
    muon_neutrino: LightProduct[Start]
    crossing: InterfaceCrossing
    parent_exit: BoundChargedKaon[Line, Binding]
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]


class ChargedKaonTwoPionTransition(NamedTuple, Generic[Line, Binding]):
    refresh: int
    charged_pion: LightProduct[ChargedPionState[Binding]]
    neutral_pion: LightProduct[NeutralPionState[Line, Binding]]
    crossing: InterfaceCrossing
    parent_exit: BoundChargedKaon[Line, Binding]
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]


class ChargedKaonThreePionTransition(NamedTuple, Generic[Line, Binding]):
    refresh: int
    first_positive_pion: LightProduct[ChargedPionState[Binding]]
    second_positive_pion: LightProduct[ChargedPionState[Binding]]
    negative_pion: LightProduct[ChargedPionState[Binding]]
    crossing: InterfaceCrossing
    parent_exit: BoundChargedKaon[Line, Binding]
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]


class ChargedKaonMixedThreePionTransition(NamedTuple, Generic[Line, Binding]):
    refresh: int
    positive_pion: LightProduct[ChargedPionState[Binding]]
    first_neutral_pion: LightProduct[NeutralPionState[Line, Binding]]
    second_neutral_pion: LightProduct[NeutralPionState[Line, Binding]]
    crossing: InterfaceCrossing
    parent_exit: BoundChargedKaon[Line, Binding]
    amplitude_modes: frozenset[JointMode]
    retained_modes: frozenset[JointMode]


def _charged_kaon_handoff(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, products: tuple[LightProduct[Start], ...], scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int,
) -> tuple[int, *tuple[LightProduct[Start], ...], InterfaceCrossing, BoundChargedKaon[Line, Binding],
           frozenset[JointMode], frozenset[JointMode]]:
    if len(kaon.lines) != 7:
        raise ValueError('A charged kaon requires seven parent line records and a separate binding.')
    state = kaon.constituents
    routed = charged_kaon_route(state, colour_exchange=colour_exchange, phase_quarters=phase_quarters)
    handoff = meson_handoff(amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale)
    return *handoff, kaon._replace(constituents=routed), frozenset(state.amplitudes), frozenset(state.retained)


def charged_kaon_transition(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, positron_start: Start, electron_neutrino_start: Start, scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> ChargedKaonTransition[Line, Binding, Start]:
    """Carry the bound kaon through its route and emit both light records."""
    products = LightProduct('positron', 1, positron_start), LightProduct('electron neutrino', 0, electron_neutrino_start)
    return ChargedKaonTransition(*_charged_kaon_handoff(
        kaon, amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    ))


def charged_kaon_muon_transition(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, positive_muon_start: Start, muon_neutrino_start: Start, scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> ChargedKaonMuonTransition[Line, Binding, Start]:
    """Start the positive muon and its neutrino on the same refresh."""
    products = LightProduct('positive muon', 1, positive_muon_start), LightProduct('muon neutrino', 0, muon_neutrino_start)
    return ChargedKaonMuonTransition(*_charged_kaon_handoff(
        kaon, amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    ))


def charged_kaon_semileptonic_transition(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, neutral_pion_start: NeutralPionState[Line, Binding], positron_start: Start,
    electron_neutrino_start: Start, scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> ChargedKaonSemileptonicTransition[Line, Binding, Start]:
    """Start the supplied bound neutral pion, positron and neutrino together."""
    products = (LightProduct('neutral pion', 0, neutral_pion_start), LightProduct('positron', 1, positron_start),
                LightProduct('electron neutrino', 0, electron_neutrino_start))
    return ChargedKaonSemileptonicTransition(*_charged_kaon_handoff(
        kaon, amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    ))


def charged_kaon_semileptonic_muon_transition(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, neutral_pion_start: NeutralPionState[Line, Binding], positive_muon_spinor: Spinor,
    muon_neutrino_start: Start, scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> ChargedKaonSemileptonicMuonTransition[Line, Binding, Start]:
    """Start the supplied pion, positive muon and prompt neutrino together."""
    products = (LightProduct('neutral pion', 0, neutral_pion_start), LightProduct('positive muon', 1, positive_muon_spinor),
                LightProduct('muon neutrino', 0, muon_neutrino_start))
    return ChargedKaonSemileptonicMuonTransition(*_charged_kaon_handoff(
        kaon, amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    ))


def charged_kaon_two_pion_transition(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, charged_pion_start: ChargedPionState[Binding], neutral_pion_start: NeutralPionState[Line, Binding],
    scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> ChargedKaonTwoPionTransition[Line, Binding]:
    """Start the two supplied bound pions at the same handoff."""
    products = LightProduct('positive pion', 1, charged_pion_start), LightProduct('neutral pion', 0, neutral_pion_start)
    return ChargedKaonTwoPionTransition(*_charged_kaon_handoff(
        kaon, amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    ))


def charged_kaon_three_pion_transition(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, positive_pion_starts: tuple[ChargedPionState[Binding], ChargedPionState[Binding]],
    negative_pion_start: ChargedPionState[Binding], scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> ChargedKaonThreePionTransition[Line, Binding]:
    """Use the same bound-kaon handoff for three charged pion starts."""
    first, second = positive_pion_starts
    products = (LightProduct('positive pion', 1, first), LightProduct('positive pion', 1, second),
                LightProduct('negative pion', -1, negative_pion_start))
    return ChargedKaonThreePionTransition(*_charged_kaon_handoff(
        kaon, amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    ))


def charged_kaon_mixed_three_pion_transition(
    kaon: BoundChargedKaon[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, positive_pion_start: ChargedPionState[Binding],
    neutral_pion_starts: tuple[NeutralPionState[Line, Binding], NeutralPionState[Line, Binding]],
    scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> ChargedKaonMixedThreePionTransition[Line, Binding]:
    """Start one charged pion and two neutral pions through the three-product handoff."""
    first, second = neutral_pion_starts
    products = (LightProduct('positive pion', 1, positive_pion_start), LightProduct('neutral pion', 0, first),
                LightProduct('neutral pion', 0, second))
    return ChargedKaonMixedThreePionTransition(*_charged_kaon_handoff(
        kaon, amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    ))


def undo_charged_kaon_transition(
    transition: ChargedKaonTransition[Line, Binding, Start] | ChargedKaonMuonTransition[Line, Binding, Start]
    | ChargedKaonSemileptonicTransition[Line, Binding, Start] | ChargedKaonSemileptonicMuonTransition[Line, Binding, Start]
    | ChargedKaonTwoPionTransition[Line, Binding] | ChargedKaonThreePionTransition[Line, Binding]
    | ChargedKaonMixedThreePionTransition[Line, Binding],
    *, scale: int, colour_exchange: tuple[int, int],
    phase_quarters: int = 0,
) -> tuple[BoundChargedKaon[Line, Binding], dict[int, dict[Carrier, complex]], int, tuple[int, ...]]:
    """Restore the bound kaon and the boundary packet, word and FIFO."""
    parent = transition.parent_exit
    restored = charged_kaon_route(
        parent.constituents, colour_exchange=colour_exchange, phase_quarters=phase_quarters, reverse=True,
    )
    # Rotation materializes the union of both sparse dictionaries. Keep the
    # original keys so explicit zero entries and absent modes stay distinct.
    constituents = restored._replace(
        amplitudes={mode: restored.amplitudes[mode] for mode in transition.amplitude_modes},
        retained={mode: restored.retained[mode] for mode in transition.retained_modes},
    )
    crossing = undo_interface_crossing(transition.crossing, scale=scale, exchange=False)
    return parent._replace(constituents=constituents), *crossing
