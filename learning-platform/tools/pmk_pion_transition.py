"""Standalone pion handoffs to light products.

The supplied light product records start together at the handoff refresh.
The inverse uses the routed parent and its coherent binding at a separate
exit, along with the same reversible interface and FIFO as the neutron.
The two-photon handoff uses Lean's width to schedule supplied photon starts.
"""

from collections.abc import Mapping
from math import isfinite, pi
from random import Random
from typing import Generic, Literal, NamedTuple, TypeVar

from pmk_actual_root_repair import Carrier
from pmk_charged_pion_timing import sample_charged_pion_decay_selection
from pmk_flavor_crossing import PAPER_VACUUM_IMPEDANCE
from pmk_interface_crossing import InterfaceCrossing, undo_interface_crossing
from pmk_meson_handoff import LightProduct as PionProduct
from pmk_meson_handoff import Start, meson_handoff
from pmk_muon_decay import ELECTRON_MASS_MEV
from pmk_muon_decay_timing import HBAR_GEV_SECONDS, sample_decay_refresh
from pmk_pion_route import PionComponent, PionState, charged_pion_route, pion_route
from pmk_walk_reference_protocol import Amplitudes


Binding = TypeVar('Binding')
Line = TypeVar('Line')

# Midpoints of the Lean pion0_value and pionDecayConstantE8_bounds in m_e units.
NEUTRAL_PION_MASS_MEV = 264.15 * ELECTRON_MASS_MEV
PION_DECAY_CONSTANT_MEV = 254.945 * ELECTRON_MASS_MEV


class NeutralPionState(NamedTuple, Generic[Line, Binding]):
    constituents: PionState
    lines: tuple[Line, Line]
    binding: Binding


class NeutralPionTransition(NamedTuple, Generic[Line, Binding, Start]):
    refresh: int
    electron: PionProduct[Start]
    positron: PionProduct[Start]
    crossing: InterfaceCrossing
    parent_exit: NeutralPionState[Line, Binding]


class NeutralPionTwoPhotonTransition(NamedTuple, Generic[Line, Binding, Start]):
    refresh: int
    first_photon: PionProduct[Start]
    second_photon: PionProduct[Start]
    crossing: InterfaceCrossing
    parent_exit: NeutralPionState[Line, Binding]


class NeutralPionDalitzTransition(NamedTuple, Generic[Line, Binding, Start]):
    refresh: int
    electron: PionProduct[Start]
    positron: PionProduct[Start]
    photon: PionProduct[Start]
    crossing: InterfaceCrossing
    parent_exit: NeutralPionState[Line, Binding]


class NeutralPionDoubleDalitzTransition(NamedTuple, Generic[Line, Binding, Start]):
    refresh: int
    first_electron: PionProduct[Start]
    first_positron: PionProduct[Start]
    second_electron: PionProduct[Start]
    second_positron: PionProduct[Start]
    crossing: InterfaceCrossing
    parent_exit: NeutralPionState[Line, Binding]


class DalitzStarts(NamedTuple, Generic[Start]):
    """Optional starts for e⁻, e⁺, γ and for the two ordered e⁻/e⁺ pairs."""

    single: tuple[Start, Start, Start] | None = None
    double: tuple[Start, Start, Start, Start] | None = None


class NeutralPionBranchingFractions(NamedTuple):
    two_photon: float
    electron_positron: float
    dalitz: float
    double_dalitz: float


class NeutralPionDecaySelection(NamedTuple):
    refresh: int
    channel: Literal['two_photon', 'electron_positron', 'dalitz', 'double_dalitz']


def _route_neutral_pion(
    pion: NeutralPionState[Line, Binding], *, colour_exchange: tuple[int, int], phase_quarters: int,
) -> NeutralPionState[Line, Binding]:
    if len(pion.lines) != 2:
        raise ValueError('A neutral pion requires two parent line records and a separate binding.')
    routed = pion_route(pion.constituents, colour_exchange=colour_exchange, phase_quarters=phase_quarters)
    return pion._replace(constituents=routed)


def neutral_pion_transition(
    pion: NeutralPionState[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, electron_start: Start, positron_start: Start, scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> NeutralPionTransition[Line, Binding, Start]:
    """Route the bound pion and hand off the electron and positron together."""
    parent_exit = _route_neutral_pion(pion, colour_exchange=colour_exchange, phase_quarters=phase_quarters)
    products = PionProduct('electron', -1, electron_start), PionProduct('positron', 1, positron_start)
    handoff = meson_handoff(amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale)
    return NeutralPionTransition(*handoff, parent_exit)


def neutral_pion_two_photon_width(
    *, mass_mev: float = NEUTRAL_PION_MASS_MEV, decay_constant_mev: float = PION_DECAY_CONSTANT_MEV,
    alpha: float = 1 / PAPER_VACUUM_IMPEDANCE,
) -> float:
    """Return Lean's two-photon partial width in MeV with anomaly coefficient one."""
    if any(not isfinite(value) or value <= 0 for value in (mass_mev, decay_constant_mev, alpha)):
        raise ValueError('The pion mass, decay constant, and alpha must be finite and positive.')
    return alpha**2 * mass_mev**3 / (32 * pi**3 * decay_constant_mev**2)


def sample_neutral_pion_two_photon_refresh(
    rng: Random, *, refresh_seconds: float, mass_mev: float = NEUTRAL_PION_MASS_MEV,
    decay_constant_mev: float = PION_DECAY_CONSTANT_MEV, alpha: float = 1 / PAPER_VACUUM_IMPEDANCE,
) -> int:
    """Sample the first eligible refresh using the two-photon partial width alone."""
    width = neutral_pion_two_photon_width(mass_mev=mass_mev, decay_constant_mev=decay_constant_mev, alpha=alpha)
    return _sample_neutral_pion_refresh(rng, width_mev=width, refresh_seconds=refresh_seconds)


def _sample_neutral_pion_refresh(rng: Random, *, width_mev: float, refresh_seconds: float) -> int:
    refresh = sample_decay_refresh(rng, rate_per_second=width_mev / (1000 * HBAR_GEV_SECONDS),
                                  refresh_seconds=refresh_seconds)
    if refresh is None:
        raise ValueError('The neutral-pion decay rate is too small to represent.')
    return refresh


def neutral_pion_branching_fractions(
    electron_pair_to_two_photon_ratio: float = 0.0,
    *, dalitz_to_two_photon_ratio: float = 0.0,
    double_dalitz_to_two_photon_ratio: float = 0.0,
) -> NeutralPionBranchingFractions:
    """Normalize the supplied widths. Lean provides only the two-photon width."""
    ratios = electron_pair_to_two_photon_ratio, dalitz_to_two_photon_ratio, double_dalitz_to_two_photon_ratio
    if any(not isfinite(ratio) or ratio < 0 for ratio in ratios):
        raise ValueError('All relative partial widths must be finite and nonnegative.')
    total = 1 + sum(ratios)
    if not isfinite(total):
        raise ValueError('The sum of relative partial widths must be finite.')
    return NeutralPionBranchingFractions(1 / total, *(ratio / total for ratio in ratios))


def sample_neutral_pion_decay_selection(
    rng: Random, *, refresh_seconds: float,
    electron_pair_to_two_photon_ratio: float = 0.0,
    dalitz_to_two_photon_ratio: float = 0.0,
    double_dalitz_to_two_photon_ratio: float = 0.0,
    mass_mev: float = NEUTRAL_PION_MASS_MEV, decay_constant_mev: float = PION_DECAY_CONSTANT_MEV,
    alpha: float = 1 / PAPER_VACUUM_IMPEDANCE,
) -> NeutralPionDecaySelection:
    """Sample a single clock from the summed widths and independently choose its channel."""
    fractions = neutral_pion_branching_fractions(
        electron_pair_to_two_photon_ratio, dalitz_to_two_photon_ratio=dalitz_to_two_photon_ratio,
        double_dalitz_to_two_photon_ratio=double_dalitz_to_two_photon_ratio,
    )
    if (fractions.electron_positron or fractions.dalitz) and mass_mev <= 2 * ELECTRON_MASS_MEV:
        raise ValueError('A positive electron-pair width requires a pion mass above the two-electron threshold.')
    if fractions.double_dalitz and mass_mev <= 4 * ELECTRON_MASS_MEV:
        raise ValueError('A positive double-Dalitz width requires a pion mass above the four-electron threshold.')
    photon_width = neutral_pion_two_photon_width(mass_mev=mass_mev, decay_constant_mev=decay_constant_mev, alpha=alpha)
    refresh = _sample_neutral_pion_refresh(
        rng, width_mev=photon_width * (1 + sum((electron_pair_to_two_photon_ratio, dalitz_to_two_photon_ratio,
                                               double_dalitz_to_two_photon_ratio))),
        refresh_seconds=refresh_seconds,
    )
    draw = rng.random()
    if draw < fractions.electron_positron:
        return NeutralPionDecaySelection(refresh, 'electron_positron')
    rare_limit = fractions.electron_positron + fractions.double_dalitz
    if draw < rare_limit:
        return NeutralPionDecaySelection(refresh, 'double_dalitz')
    if draw < rare_limit + fractions.dalitz:
        return NeutralPionDecaySelection(refresh, 'dalitz')
    return NeutralPionDecaySelection(refresh, 'two_photon')


def neutral_pion_two_photon_transition(
    pion: NeutralPionState[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, photon_starts: tuple[Start, Start], scale: int, colour_exchange: tuple[int, int],
    phase_quarters: int = 0,
) -> NeutralPionTwoPhotonTransition[Line, Binding, Start]:
    """Start the two supplied photon records at the same refresh."""
    first, second = photon_starts
    products = PionProduct('photon', 0, first), PionProduct('photon', 0, second)
    parent_exit = _route_neutral_pion(pion, colour_exchange=colour_exchange, phase_quarters=phase_quarters)
    handoff = meson_handoff(amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale)
    return NeutralPionTwoPhotonTransition(*handoff, parent_exit)


def sample_timed_neutral_pion_two_photon_transition(
    pion: NeutralPionState[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, photon_starts: tuple[Start, Start], scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0, mass_mev: float = NEUTRAL_PION_MASS_MEV,
    decay_constant_mev: float = PION_DECAY_CONSTANT_MEV, alpha: float = 1 / PAPER_VACUUM_IMPEDANCE,
) -> NeutralPionTwoPhotonTransition[Line, Binding, Start]:
    """Schedule the supplied photons using Lean's two-photon partial width."""
    refresh = sample_neutral_pion_two_photon_refresh(
        rng, refresh_seconds=refresh_seconds, mass_mev=mass_mev, decay_constant_mev=decay_constant_mev, alpha=alpha,
    )
    return neutral_pion_two_photon_transition(
        pion, amplitudes, fine_word, records, refresh=refresh, photon_starts=photon_starts, scale=scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )


def neutral_pion_dalitz_transition(
    pion: NeutralPionState[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, daughter_starts: tuple[Start, Start, Start], scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> NeutralPionDalitzTransition[Line, Binding, Start]:
    """Hand off the supplied electron, positron, and photon starts together."""
    parent_exit = _route_neutral_pion(pion, colour_exchange=colour_exchange, phase_quarters=phase_quarters)
    electron, positron, photon = daughter_starts
    products = PionProduct('electron', -1, electron), PionProduct('positron', 1, positron), PionProduct('photon', 0, photon)
    handoff = meson_handoff(amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale)
    return NeutralPionDalitzTransition(*handoff, parent_exit)


def neutral_pion_double_dalitz_transition(
    pion: NeutralPionState[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, daughter_starts: tuple[Start, Start, Start, Start], scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> NeutralPionDoubleDalitzTransition[Line, Binding, Start]:
    """Hand off two supplied electron–positron pairs on the same refresh."""
    parent_exit = _route_neutral_pion(pion, colour_exchange=colour_exchange, phase_quarters=phase_quarters)
    first_e, first_p, second_e, second_p = daughter_starts
    products = (PionProduct('electron', -1, first_e), PionProduct('positron', 1, first_p),
                PionProduct('electron', -1, second_e), PionProduct('positron', 1, second_p))
    handoff = meson_handoff(amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale)
    return NeutralPionDoubleDalitzTransition(*handoff, parent_exit)


def sample_timed_neutral_pion_decay(
    pion: NeutralPionState[Line, Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, electron_start: Start,
    positron_start: Start, photon_starts: tuple[Start, Start], scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0, dalitz_starts: DalitzStarts[Start] = DalitzStarts(),
    electron_pair_to_two_photon_ratio: float = 0.0,
    dalitz_to_two_photon_ratio: float = 0.0,
    double_dalitz_to_two_photon_ratio: float = 0.0,
    mass_mev: float = NEUTRAL_PION_MASS_MEV, decay_constant_mev: float = PION_DECAY_CONSTANT_MEV,
    alpha: float = 1 / PAPER_VACUUM_IMPEDANCE,
) -> (NeutralPionTransition[Line, Binding, Start] | NeutralPionTwoPhotonTransition[Line, Binding, Start]
      | NeutralPionDalitzTransition[Line, Binding, Start] | NeutralPionDoubleDalitzTransition[Line, Binding, Start]):
    """Schedule supplied starts. Only the two-photon width is available by default."""
    if (dalitz_to_two_photon_ratio > 0 and dalitz_starts.single is None
            or double_dalitz_to_two_photon_ratio > 0 and dalitz_starts.double is None):
        raise ValueError('Supply the daughter starts for each enabled Dalitz channel.')
    refresh, channel = sample_neutral_pion_decay_selection(
        rng, refresh_seconds=refresh_seconds, electron_pair_to_two_photon_ratio=electron_pair_to_two_photon_ratio,
        dalitz_to_two_photon_ratio=dalitz_to_two_photon_ratio,
        double_dalitz_to_two_photon_ratio=double_dalitz_to_two_photon_ratio,
        mass_mev=mass_mev, decay_constant_mev=decay_constant_mev, alpha=alpha,
    )
    if channel == 'electron_positron':
        return neutral_pion_transition(
            pion, amplitudes, fine_word, records, refresh=refresh, electron_start=electron_start,
            positron_start=positron_start, scale=scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
        )
    if channel == 'dalitz':
        if dalitz_starts.single is None:
            raise ValueError('The single-Dalitz handoff requires supplied daughter starts.')
        return neutral_pion_dalitz_transition(
            pion, amplitudes, fine_word, records, refresh=refresh, daughter_starts=dalitz_starts.single, scale=scale,
            colour_exchange=colour_exchange, phase_quarters=phase_quarters,
        )
    if channel == 'double_dalitz':
        if dalitz_starts.double is None:
            raise ValueError('The double-Dalitz handoff requires supplied daughter starts.')
        return neutral_pion_double_dalitz_transition(
            pion, amplitudes, fine_word, records, refresh=refresh, daughter_starts=dalitz_starts.double, scale=scale,
            colour_exchange=colour_exchange, phase_quarters=phase_quarters,
        )
    return neutral_pion_two_photon_transition(
        pion, amplitudes, fine_word, records, refresh=refresh, photon_starts=photon_starts, scale=scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )


def undo_neutral_pion_transition(
    transition: NeutralPionTransition[Line, Binding, Start] | NeutralPionTwoPhotonTransition[Line, Binding, Start]
    | NeutralPionDalitzTransition[Line, Binding, Start] | NeutralPionDoubleDalitzTransition[Line, Binding, Start],
    *, scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> tuple[NeutralPionState[Line, Binding], dict[int, dict[Carrier, complex]], int, tuple[int, ...]]:
    """Undo the complete pion route and reverse the boundary crossing."""
    parent = _route_neutral_pion(transition.parent_exit, colour_exchange=colour_exchange, phase_quarters=phase_quarters)
    crossing = undo_interface_crossing(transition.crossing, scale=scale, exchange=False)
    return parent, *crossing


def undo_neutral_pion_two_photon_transition(
    transition: NeutralPionTwoPhotonTransition[Line, Binding, Start],
    *, scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> tuple[NeutralPionState[Line, Binding], dict[int, dict[Carrier, complex]], int, tuple[int, ...], tuple[Start, Start]]:
    """Restore the pion and boundary state and recover both supplied photon starts."""
    restored = undo_neutral_pion_transition(
        transition, scale=scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    return *restored, (transition.first_photon.start, transition.second_photon.start)


def undo_neutral_pion_dalitz_transition(
    transition: NeutralPionDalitzTransition[Line, Binding, Start] | NeutralPionDoubleDalitzTransition[Line, Binding, Start],
    *, scale: int, colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> tuple[NeutralPionState[Line, Binding], dict[int, dict[Carrier, complex]], int, tuple[int, ...],
           tuple[Start, Start, Start] | tuple[Start, Start, Start, Start]]:
    """Recover the full pion and the exact supplied starts in their original order."""
    restored = undo_neutral_pion_transition(
        transition, scale=scale, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    )
    if isinstance(transition, NeutralPionDalitzTransition):
        return *restored, (transition.electron.start, transition.positron.start, transition.photon.start)
    return *restored, (transition.first_electron.start, transition.first_positron.start,
                       transition.second_electron.start, transition.second_positron.start)


class ChargedPionState(NamedTuple, Generic[Binding]):
    constituents: PionComponent
    binding: Binding


class ChargedPionTransition(NamedTuple, Generic[Binding, Start]):
    refresh: int
    positron: PionProduct[Start]
    electron_neutrino: PionProduct[Start]
    crossing: InterfaceCrossing
    parent_exit: ChargedPionState[Binding]


class ChargedPionMuonTransition(NamedTuple, Generic[Binding, Start]):
    refresh: int
    positive_muon: PionProduct[Start]
    muon_neutrino: PionProduct[Start]
    crossing: InterfaceCrossing
    parent_exit: ChargedPionState[Binding]


class NegativePionTransition(NamedTuple, Generic[Binding, Start]):
    refresh: int
    electron: PionProduct[Start]
    electron_antineutrino: PionProduct[Start]
    crossing: InterfaceCrossing
    parent_exit: ChargedPionState[Binding]


class NegativePionMuonTransition(NamedTuple, Generic[Binding, Start]):
    refresh: int
    negative_muon: PionProduct[Start]
    muon_antineutrino: PionProduct[Start]
    crossing: InterfaceCrossing
    parent_exit: ChargedPionState[Binding]


def _charged_pion_handoff(
    pion: ChargedPionState[Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, products: tuple[PionProduct[Start], PionProduct[Start]], scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int, charge: int = 1,
) -> tuple[int, PionProduct[Start], PionProduct[Start], InterfaceCrossing, ChargedPionState[Binding]]:
    routed = charged_pion_route(pion.constituents, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
                               charge=charge)
    handoff, first, second, crossing = meson_handoff(
        amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale,
    )
    return handoff, first, second, crossing, ChargedPionState(routed, pion.binding)


def charged_pion_transition(
    pion: ChargedPionState[Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, positron_start: Start, electron_neutrino_start: Start, scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> ChargedPionTransition[Binding, Start]:
    """Emit the two light records together and retain the reversible exits."""
    products = PionProduct('positron', 1, positron_start), PionProduct('electron neutrino', 0, electron_neutrino_start)
    return ChargedPionTransition(*_charged_pion_handoff(
        pion, amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    ))


def charged_pion_muon_transition(
    pion: ChargedPionState[Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, positive_muon_start: Start, muon_neutrino_start: Start, scale: int,
    colour_exchange: tuple[int, int], phase_quarters: int = 0,
) -> ChargedPionMuonTransition[Binding, Start]:
    """Hand off the positive muon and its neutrino at the same refresh."""
    products = PionProduct('positive muon', 1, positive_muon_start), PionProduct('muon neutrino', 0, muon_neutrino_start)
    return ChargedPionMuonTransition(*_charged_pion_handoff(
        pion, amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters,
    ))


def sample_timed_charged_pion_decay(
    pion: ChargedPionState[Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, positron_start: Start, electron_neutrino_start: Start,
    positive_muon_start: Start, muon_neutrino_start: Start, scale: int, colour_exchange: tuple[int, int],
    phase_quarters: int = 0,
) -> ChargedPionTransition[Binding, Start] | ChargedPionMuonTransition[Binding, Start]:
    """Run the selected electronic or muonic handoff with its supplied product starts."""
    refresh, channel = sample_charged_pion_decay_selection(rng, refresh_seconds=refresh_seconds)
    if channel == 'electron':
        return charged_pion_transition(
            pion, amplitudes, fine_word, records, refresh=refresh, positron_start=positron_start,
            electron_neutrino_start=electron_neutrino_start, scale=scale,
            colour_exchange=colour_exchange, phase_quarters=phase_quarters,
        )
    return charged_pion_muon_transition(
        pion, amplitudes, fine_word, records, refresh=refresh, positive_muon_start=positive_muon_start,
        muon_neutrino_start=muon_neutrino_start, scale=scale, colour_exchange=colour_exchange,
        phase_quarters=phase_quarters,
    )


def sample_timed_negative_pion_decay(
    pion: ChargedPionState[Binding], amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, electron_start: Start, electron_antineutrino_start: Start,
    negative_muon_start: Start, muon_antineutrino_start: Start, scale: int, colour_exchange: tuple[int, int],
    phase_quarters: int = 0,
) -> NegativePionTransition[Binding, Start] | NegativePionMuonTransition[Binding, Start]:
    """Use the charged-pion clock with charge-conjugate daughter records."""
    refresh, channel = sample_charged_pion_decay_selection(rng, refresh_seconds=refresh_seconds)
    if channel == 'electron':
        products = PionProduct('electron', -1, electron_start), PionProduct('electron antineutrino', 0, electron_antineutrino_start)
        return NegativePionTransition(*_charged_pion_handoff(
            pion, amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale,
            colour_exchange=colour_exchange, phase_quarters=phase_quarters, charge=-1,
        ))
    products = PionProduct('negative muon', -1, negative_muon_start), PionProduct('muon antineutrino', 0, muon_antineutrino_start)
    return NegativePionMuonTransition(*_charged_pion_handoff(
        pion, amplitudes, fine_word, records, refresh=refresh, products=products, scale=scale,
        colour_exchange=colour_exchange, phase_quarters=phase_quarters, charge=-1,
    ))


def undo_charged_pion_transition(
    transition: ChargedPionTransition[Binding, Start] | ChargedPionMuonTransition[Binding, Start]
    | NegativePionTransition[Binding, Start] | NegativePionMuonTransition[Binding, Start],
    *, scale: int, colour_exchange: tuple[int, int],
    phase_quarters: int = 0,
) -> tuple[ChargedPionState[Binding], dict[int, dict[Carrier, complex]], int, tuple[int, ...]]:
    """Restore the pion, boundary amplitudes, fine latency word, and FIFO."""
    parent = transition.parent_exit
    charge = -1 if isinstance(transition, (NegativePionTransition, NegativePionMuonTransition)) else 1
    constituents = charged_pion_route(parent.constituents, colour_exchange=colour_exchange, phase_quarters=phase_quarters,
                                      charge=charge)
    crossing = undo_interface_crossing(transition.crossing, scale=scale, exchange=False)
    return ChargedPionState(constituents, parent.binding), *crossing
