"""Paper V's exits as standalone reversible tau handoffs.

Section XI.G lists five exits, and Table II supplies the total rate inputs.
The exit is selected in advance. Supplied daughter records and
the reversible boundary crossing carry the information for the inverse.
"""

from collections.abc import Mapping
from random import Random
from typing import Generic, NamedTuple

from pmk_actual_root_repair import Carrier
from pmk_interface_crossing import InterfaceCrossing, interface_crossing, undo_interface_crossing
from pmk_meson_handoff import LightProduct, Start, meson_handoff
from pmk_meson_loop import COLOUR_PAIR_NORM, JointMode, conjugate_wall_loop, cross_colour_pair_component, prepare_colour_pair
from pmk_muon_decay import MuonDaughterStarts, Spinor, undo_muon_decay_event
from pmk_muon_decay_timing import TimedMuonDecay, sample_decay_refresh, sample_timed_muon_decay_event
from pmk_walk_reference_protocol import Amplitudes
from pmk_weak_decay_timing import weak_decay_rate
from pmk_wire_schedule import WireLabel


TAU_DECAY_RATE_PER_SECOND = weak_decay_rate(1776.9, exit_channels=5)


class TauElectronTransition(NamedTuple, Generic[Start]):
    refresh: int
    electron: LightProduct[Start]
    tau_neutrino: LightProduct[Start]
    electron_antineutrino: LightProduct[Start]
    crossing: InterfaceCrossing


class TauMuonTransition(NamedTuple, Generic[Start]):
    refresh: int
    muon: LightProduct[Spinor]
    tau_neutrino: LightProduct[Start]
    muon_antineutrino: LightProduct[Start]
    crossing: InterfaceCrossing


class TauMuonDecayChain(NamedTuple, Generic[Start]):
    tau_refresh: int
    tau_neutrino: LightProduct[Start]
    muon_antineutrino: LightProduct[Start]
    muon_decay: TimedMuonDecay[Start]
    tau_boundary_amplitudes: dict[int, dict[Carrier, complex]]
    tau_outgoing_record: int


class TauColourTransition(NamedTuple, Generic[Start]):
    refresh: int
    colour: int  # matched colour on d and anticolour on anti-u
    down_wire: WireLabel
    antiup_wire: WireLabel
    pair_amplitudes: dict[tuple[int, int], complex]
    tau_neutrino: LightProduct[Start]
    crossing: InterfaceCrossing


class TauSingletTransition(NamedTuple, Generic[Start]):
    refresh: int
    down_wire: WireLabel
    antiup_wire: WireLabel
    pair_coefficients: dict[JointMode, complex]  # common 1/sqrt(3) factor held separately
    tau_neutrino: LightProduct[Start]
    crossing: InterfaceCrossing

    @property
    def pair_amplitudes(self) -> dict[JointMode, complex]:
        return {mode: coefficient / COLOUR_PAIR_NORM for mode, coefficient in self.pair_coefficients.items()}


def _sample_timed_tau_crossing(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, scale: int,
) -> tuple[int, InterfaceCrossing]:
    refresh = _sample_tau_refresh(rng, refresh_seconds=refresh_seconds)
    return refresh, interface_crossing(amplitudes, fine_word, records, scale=scale, exchange=False)


def _sample_tau_refresh(rng: Random, *, refresh_seconds: float) -> int:
    refresh = sample_decay_refresh(rng, rate_per_second=TAU_DECAY_RATE_PER_SECOND, refresh_seconds=refresh_seconds)
    assert refresh is not None
    return refresh


def sample_timed_tau_electron_transition(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, electron_start: Start, tau_neutrino_start: Start,
    electron_antineutrino_start: Start, scale: int,
) -> TauElectronTransition[Start]:
    """Schedule τ⁻ → e⁻ ντ ν̄e, conditional on the electron exit."""
    refresh, crossing = _sample_timed_tau_crossing(
        amplitudes, fine_word, records, rng=rng, refresh_seconds=refresh_seconds, scale=scale,
    )
    return TauElectronTransition(
        refresh,
        LightProduct('electron', -1, electron_start),
        LightProduct('tau neutrino', 0, tau_neutrino_start),
        LightProduct('electron antineutrino', 0, electron_antineutrino_start),
        crossing,
    )


def undo_tau_electron_transition(
    event: TauElectronTransition[Start], *, scale: int,
) -> tuple[dict[int, dict[Carrier, complex]], int, tuple[int, ...], Start, Start, Start]:
    """Restore the full boundary input and recover the three supplied records."""
    amplitudes, fine_word, records = undo_interface_crossing(event.crossing, scale=scale, exchange=False)
    return (amplitudes, fine_word, records, event.electron.start,
            event.tau_neutrino.start, event.electron_antineutrino.start)


def sample_timed_tau_muon_transition(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, muon_spinor: Spinor, tau_neutrino_start: Start,
    muon_antineutrino_start: Start, scale: int,
) -> TauMuonTransition[Start]:
    """Schedule τ⁻ → μ⁻ ντ ν̄μ, conditional on the muon exit."""
    refresh, crossing = _sample_timed_tau_crossing(
        amplitudes, fine_word, records, rng=rng, refresh_seconds=refresh_seconds, scale=scale,
    )
    return TauMuonTransition(
        refresh, LightProduct('muon', -1, muon_spinor), LightProduct('tau neutrino', 0, tau_neutrino_start),
        LightProduct('muon antineutrino', 0, muon_antineutrino_start), crossing,
    )


def sample_timed_tau_muon_chain(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, muon_spinor: Spinor, tau_neutrino_start: Start,
    muon_antineutrino_start: Start, tau_scale: int, muon_scale: int,
    muon_daughter_starts: MuonDaughterStarts[Start] | None = None,
) -> TauMuonDecayChain[Start]:
    """Start the muon's own proper-time timer at the tau handoff."""
    handoff = sample_timed_tau_muon_transition(
        amplitudes, fine_word, records, rng=rng, refresh_seconds=refresh_seconds, muon_spinor=muon_spinor,
        tau_neutrino_start=tau_neutrino_start, muon_antineutrino_start=muon_antineutrino_start, scale=tau_scale,
    )
    crossing = handoff.crossing
    muon_decay = sample_timed_muon_decay_event(
        handoff.muon.start, crossing.coarse_word, crossing.records, rng=rng,
        scale=muon_scale, refresh_seconds=refresh_seconds, daughter_starts=muon_daughter_starts,
    )
    return TauMuonDecayChain(handoff.refresh, handoff.tau_neutrino, handoff.muon_antineutrino, muon_decay,
                             crossing.amplitudes, crossing.outgoing_record)


def undo_tau_muon_chain(
    chain: TauMuonDecayChain[Start], *, tau_scale: int, muon_scale: int,
) -> tuple[dict[int, dict[Carrier, complex]], int, tuple[int, ...], Spinor, Start, Start, MuonDaughterStarts[Start] | None]:
    """Recover the intermediate muon and crossing data before reversing the tau."""
    spinor, tau_coarse_word, tau_records, daughter_starts = undo_muon_decay_event(chain.muon_decay.event, scale=muon_scale)
    crossing = InterfaceCrossing(chain.tau_boundary_amplitudes, tau_coarse_word, chain.tau_outgoing_record, tau_records)
    amplitudes, fine_word, records = undo_interface_crossing(crossing, scale=tau_scale, exchange=False)
    return amplitudes, fine_word, records, spinor, chain.tau_neutrino.start, chain.muon_antineutrino.start, daughter_starts


def sample_timed_tau_colour_transition(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, colour: int, down_wire: WireLabel, antiup_wire: WireLabel,
    pair_amplitudes: Mapping[tuple[int, int], complex], tau_neutrino_start: Start, scale: int,
) -> TauColourTransition[Start]:
    """Route one supplied colour component of τ⁻ → d anti-u ντ.

    Use the charge conjugate of Paper V's u anti-d inventory for τ⁻.
    The Paper V total clock sets the wait for this preselected component.
    The two-wall routing supplies neither singlet preparation nor hadronization.
    """
    _validate_tau_quark_wires(down_wire, antiup_wire)
    down_wire, antiup_wire, routed_pair = cross_colour_pair_component(
        down_wire, antiup_wire, pair_amplitudes, colour=colour,
    )
    refresh, crossing = _sample_timed_tau_crossing(
        amplitudes, fine_word, records, rng=rng, refresh_seconds=refresh_seconds, scale=scale,
    )
    return TauColourTransition(refresh, colour, down_wire, antiup_wire, routed_pair,
                               LightProduct('tau neutrino', 0, tau_neutrino_start), crossing)


def undo_tau_colour_transition(
    event: TauColourTransition[Start], *, scale: int,
) -> tuple[dict[int, dict[Carrier, complex]], int, tuple[int, ...], int, WireLabel, WireLabel,
           dict[tuple[int, int], complex], Start]:
    """Reverse the two quark routes and restore the tau boundary input."""
    down_wire, antiup_wire, pair_amplitudes = cross_colour_pair_component(
        event.down_wire, event.antiup_wire, event.pair_amplitudes, colour=event.colour,
    )
    amplitudes, fine_word, records = undo_interface_crossing(event.crossing, scale=scale, exchange=False)
    return amplitudes, fine_word, records, event.colour, down_wire, antiup_wire, pair_amplitudes, event.tau_neutrino.start


def _validate_tau_quark_wires(down_wire: WireLabel, antiup_wire: WireLabel) -> None:
    if ((down_wire.protocol, antiup_wire.protocol) != ('down', 'up')
            or down_wire.generation != antiup_wire.generation or down_wire.active == antiup_wire.active):
        raise ValueError('The tau colour exit requires down and antiup legs of the same generation on opposite walls.')


def sample_timed_tau_singlet_transition(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, rng: Random, refresh_seconds: float, down_wire: WireLabel, antiup_wire: WireLabel,
    pair_amplitudes: Mapping[tuple[int, int], complex], tau_neutrino_start: Start, scale: int,
) -> TauSingletTransition[Start]:
    """Hand off one coherent d anti-u singlet at the Paper V tau refresh."""
    refresh = _sample_tau_refresh(rng, refresh_seconds=refresh_seconds)
    return tau_singlet_transition(
        amplitudes, fine_word, records, refresh=refresh, down_wire=down_wire, antiup_wire=antiup_wire,
        pair_amplitudes=pair_amplitudes, tau_neutrino_start=tau_neutrino_start, scale=scale,
    )


def tau_singlet_transition(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    *, refresh: int, down_wire: WireLabel, antiup_wire: WireLabel,
    pair_amplitudes: Mapping[tuple[int, int], complex], tau_neutrino_start: Start, scale: int,
) -> TauSingletTransition[Start]:
    """Route a supplied singlet payload at its assigned refresh."""
    _validate_tau_quark_wires(down_wire, antiup_wire)
    down_wire, antiup_wire, routed_pair = conjugate_wall_loop(
        down_wire, antiup_wire, prepare_colour_pair(pair_amplitudes, normalized=False),
        colour_exchange=(0, 0), phase_quarters=0,
    )
    refresh, neutrino, crossing = meson_handoff(
        amplitudes, fine_word, records, refresh=refresh,
        products=(LightProduct('tau neutrino', 0, tau_neutrino_start),), scale=scale,
    )
    return TauSingletTransition(refresh, down_wire, antiup_wire, routed_pair, neutrino, crossing)


def undo_tau_singlet_transition(
    event: TauSingletTransition[Start], *, scale: int,
) -> tuple[dict[int, dict[Carrier, complex]], int, tuple[int, ...], WireLabel, WireLabel,
           dict[tuple[int, int], complex], Start]:
    """Undo the wall permutations and remove the known singlet factor exactly."""
    down_wire, antiup_wire, pair = conjugate_wall_loop(
        event.down_wire, event.antiup_wire, event.pair_coefficients, colour_exchange=(0, 0), phase_quarters=0,
    )
    # The loop checks that all three coefficients agree. Read a copy of each
    # carrier coefficient from the exact representation of the singlet.
    pair_amplitudes = {(left, right): coefficient for ((colour, left), (_, right)), coefficient in pair.items() if colour == 0}
    amplitudes, fine_word, records = undo_interface_crossing(event.crossing, scale=scale, exchange=False)
    return amplitudes, fine_word, records, down_wire, antiup_wire, pair_amplitudes, event.tau_neutrino.start
