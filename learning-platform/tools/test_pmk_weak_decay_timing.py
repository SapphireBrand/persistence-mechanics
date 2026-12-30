from math import exp, expm1, fsum, sqrt
from random import Random
from unittest import TestCase

import numpy as np

from pmk_actual_root_repair import LIVE_CARRIERS
from pmk_ckm import ckm_matrix
from pmk_dimensional_promotion import dimensional_promotion_amplitude
from pmk_flavor_crossing import rotate_flavor_amplitudes
from pmk_muon_decay import MuonDaughterStarts
from pmk_muon_decay_timing import MUON_DECAY_RATE_PER_SECOND, PAPER_V_MUON_MASS_MEV, sample_decay_refresh, sample_muon_decay_refresh
from pmk_tau_nonstrange_split import split_tau_nonstrange_amplitudes, tau_nonstrange_tick_cost
from pmk_tau_transition import (
    TAU_DECAY_RATE_PER_SECOND, sample_timed_tau_colour_transition, sample_timed_tau_electron_transition,
    sample_timed_tau_muon_chain, sample_timed_tau_singlet_transition, tau_singlet_transition, undo_tau_colour_transition,
    undo_tau_electron_transition, undo_tau_muon_chain, undo_tau_singlet_transition,
)
from pmk_weak_decay_timing import weak_decay_rate
from pmk_wire_schedule import WireLabel


class WeakDecayTimingTests(TestCase):
    def test_rate_factors_and_muon_anchor(self) -> None:
        self.assertEqual(weak_decay_rate(PAPER_V_MUON_MASS_MEV, exit_channels=1), MUON_DECAY_RATE_PER_SECOND)
        rate = weak_decay_rate(2 * PAPER_V_MUON_MASS_MEV, exit_channels=3, ckm_abs_squared=0.25, phase_space_factor=0.5)
        self.assertAlmostEqual(rate / MUON_DECAY_RATE_PER_SECOND, 12)
        self.assertEqual(
            sample_decay_refresh(Random(17), rate_per_second=MUON_DECAY_RATE_PER_SECOND, refresh_seconds=1e-9),
            sample_muon_decay_refresh(Random(17), refresh_seconds=1e-9),
        )

    def test_closed_exits_never_trigger(self) -> None:
        for factors in ({'exit_channels': 0}, {'exit_channels': 1, 'ckm_abs_squared': 0},
                        {'exit_channels': 1, 'phase_space_factor': 0}):
            rng = Random(43)
            state = rng.getstate()
            rate = weak_decay_rate(PAPER_V_MUON_MASS_MEV, **factors)
            self.assertEqual(rate, 0)
            self.assertIsNone(sample_decay_refresh(rng, rate_per_second=rate, refresh_seconds=1e-16))
            self.assertEqual(rng.getstate(), state)

    def test_tau_lifetime_compared_with_paper_v(self) -> None:
        rate = TAU_DECAY_RATE_PER_SECOND
        self.assertAlmostEqual(1e13 / rate, 3.26180, places=5)
        self.assertAlmostEqual((1e13 / rate) / 3.27 - 1, -0.00251, places=5)

        refresh_seconds = 1e-16
        expected = refresh_seconds / -expm1(-rate * refresh_seconds)
        rng = Random(43)
        count = 20_000
        samples = [sample_decay_refresh(rng, rate_per_second=rate, refresh_seconds=refresh_seconds)
                   for _ in range(count)]
        observed = refresh_seconds * fsum(samples) / count
        self.assertAlmostEqual(observed, expected, delta=4 * expected / count**0.5)

    def test_timed_tau_electron_handoff_restores_full_input(self) -> None:
        plus, minus = LIVE_CARRIERS
        amplitudes = {1: {plus: 0.5 + 0.25j, minus: -0.125j}, 0: {minus: -0.25 + 0.5j}}
        starts = ('electron packet', 'tau-neutrino packet', 'electron-antineutrino packet')
        refresh_seconds = 1e-16
        expected_refresh = sample_decay_refresh(
            Random(43), rate_per_second=weak_decay_rate(1776.9, exit_channels=5), refresh_seconds=refresh_seconds,
        )
        for fine_word, records, expected_outgoing, expected_buffer in (
            (-23, (3, 5, 7), 3, (5, 7, 1)), (23, (), 5, ()),
        ):
            with self.subTest(fine_word=fine_word, records=records):
                event = sample_timed_tau_electron_transition(
                    amplitudes, fine_word, records, rng=Random(43), refresh_seconds=refresh_seconds, scale=6,
                    electron_start=starts[0], tau_neutrino_start=starts[1], electron_antineutrino_start=starts[2],
                )
                self.assertEqual(event.refresh, expected_refresh)
                self.assertEqual((event.electron, event.tau_neutrino, event.electron_antineutrino), (
                    ('electron', -1, starts[0]), ('tau neutrino', 0, starts[1]), ('electron antineutrino', 0, starts[2]),
                ))
                self.assertEqual(event.crossing.amplitudes, {0: amplitudes[1], 1: amplitudes[0]})
                self.assertEqual(event.crossing.outgoing_record, expected_outgoing)
                self.assertEqual(event.crossing.records, expected_buffer)
                self.assertEqual(undo_tau_electron_transition(event, scale=6), (amplitudes, fine_word, records, *starts))

    def test_tau_muon_chain_reuses_both_clocks_and_restores_full_input(self) -> None:
        plus, minus = LIVE_CARRIERS
        amplitudes = {1: {plus: 0.5 + 0.25j, minus: -0.125j}, 0: {minus: -0.25 + 0.5j}}
        spinor = (0.6j, -0.8 + 0j)
        prompt = ('prompt tau-neutrino packet', 'prompt muon-antineutrino packet')
        daughters = MuonDaughterStarts('electron packet', 'secondary muon-neutrino packet', 'electron-antineutrino packet')
        refresh_seconds = 1e-16
        reference_rng = Random(43)
        tau_refresh = sample_decay_refresh(
            reference_rng, rate_per_second=TAU_DECAY_RATE_PER_SECOND, refresh_seconds=refresh_seconds,
        )
        muon_wait = sample_muon_decay_refresh(reference_rng, refresh_seconds=refresh_seconds)
        for fine_word, records, tau_outgoing, muon_outgoing, final_buffer in (
            (-23, (3, 5, 7), 3, 5, (7, 1, 2)), (23, (), 5, 0, ()),
        ):
            with self.subTest(fine_word=fine_word, records=records):
                chain = sample_timed_tau_muon_chain(
                    amplitudes, fine_word, records, rng=Random(43), refresh_seconds=refresh_seconds,
                    muon_spinor=spinor, tau_neutrino_start=prompt[0], muon_antineutrino_start=prompt[1],
                    tau_scale=6, muon_scale=3, muon_daughter_starts=daughters,
                )
                self.assertEqual((chain.tau_refresh, chain.muon_decay.refresh), (tau_refresh, muon_wait))
                self.assertEqual((chain.tau_neutrino, chain.muon_antineutrino), (
                    ('tau neutrino', 0, prompt[0]), ('muon antineutrino', 0, prompt[1]),
                ))
                self.assertEqual(chain.tau_outgoing_record, tau_outgoing)
                muon_event = chain.muon_decay.event
                self.assertEqual(muon_event.decay.electron_spinor, spinor)
                self.assertEqual(muon_event.decay.outgoing_record, muon_outgoing)
                self.assertEqual(muon_event.decay.records, final_buffer)
                self.assertEqual(muon_event.daughter_starts, daughters)
                self.assertEqual(undo_tau_muon_chain(chain, tau_scale=6, muon_scale=3), (
                    amplitudes, fine_word, records, spinor, *prompt, daughters,
                ))

    def test_all_three_tau_colour_exits_reverse(self) -> None:
        plus, minus = LIVE_CARRIERS
        amplitudes = {1: {plus: 0.5 + 0.25j, minus: -0.125j}, 0: {minus: -0.25 + 0.5j}}
        pair = {(0, 7): 0.5j, (0, 2): -0.25, (5, 2): 0.125 + 0.5j}
        fine_word, records, scale = -23, (3, 5, 7), 6
        neutrino = ('tau neutrino packet', 0.5j)
        refresh_seconds = 1e-16
        expected_refresh = sample_decay_refresh(
            Random(43), rate_per_second=TAU_DECAY_RATE_PER_SECOND, refresh_seconds=refresh_seconds,
        )
        for colour in range(3):
            for active in (False, True):
                with self.subTest(colour=colour, down_starts_active=active):
                    down = WireLabel(0, 'down', active, 3)
                    antiup = WireLabel(0, 'up', not active, 4)
                    event = sample_timed_tau_colour_transition(
                        amplitudes, fine_word, records, rng=Random(43), refresh_seconds=refresh_seconds,
                        colour=colour, down_wire=down, antiup_wire=antiup, pair_amplitudes=pair,
                        tau_neutrino_start=neutrino, scale=scale,
                    )
                    self.assertEqual((event.refresh, event.colour), (expected_refresh, colour))
                    self.assertEqual(event.down_wire, down._replace(active=not active))
                    self.assertEqual(event.antiup_wire, antiup._replace(active=active))
                    self.assertEqual(event.pair_amplitudes, pair)
                    self.assertEqual(event.tau_neutrino, ('tau neutrino', 0, neutrino))
                    self.assertEqual((event.crossing.coarse_word, event.crossing.outgoing_record, event.crossing.records),
                                     (-4, 3, (5, 7, 1)))
                    self.assertEqual(undo_tau_colour_transition(event, scale=scale), (
                        amplitudes, fine_word, records, colour, down, antiup, pair, neutrino,
                    ))

    def test_tau_coherent_singlet_is_invariant_and_reverses_exactly(self) -> None:
        plus, minus = LIVE_CARRIERS
        amplitudes = {1: {plus: 0.2 + 0.3j}, 0: {minus: -0.1j}}
        pair = {(0, 7): 0.31 + 0.72j, (5, 2): -0.42j, (5, 4): 0j}
        down = WireLabel(0, 'down', False, 3)
        antiup = WireLabel(0, 'up', True, 4)
        neutrino = ('tau neutrino packet', 0.5j)
        refresh_seconds, scale = 1e-16, 6
        # A common SU(3) frame change mixing colours 0 and 1 with complex phases.
        rotation = np.array([[0.6, 0.8j, 0], [0.8j, 0.6, 0], [0, 0, 1]])
        for fine_word, records in ((-23, (3, 5, 7)), (23, ())):
            with self.subTest(fine_word=fine_word, records=records):
                rng = Random(43)
                reference_rng = Random(43)
                expected_refresh = sample_decay_refresh(
                    reference_rng, rate_per_second=TAU_DECAY_RATE_PER_SECOND, refresh_seconds=refresh_seconds,
                )
                event = sample_timed_tau_singlet_transition(
                    amplitudes, fine_word, records, rng=rng, refresh_seconds=refresh_seconds,
                    down_wire=down, antiup_wire=antiup, pair_amplitudes=pair, tau_neutrino_start=neutrino, scale=scale,
                )
                self.assertEqual(event.refresh, expected_refresh)
                self.assertEqual(rng.getstate(), reference_rng.getstate())
                self.assertEqual(event.down_wire, down._replace(active=True))
                self.assertEqual(event.antiup_wire, antiup._replace(active=False))
                self.assertEqual(len(event.pair_amplitudes), 3 * len(pair))
                self.assertAlmostEqual(sum(abs(a)**2 for a in event.pair_amplitudes.values()), sum(abs(a)**2 for a in pair.values()))
                for (left, right), carrier_amplitude in pair.items():
                    matrix = np.array([[event.pair_amplitudes.get(((c, left), (d, right)), 0)
                                        for d in range(3)] for c in range(3)])
                    np.testing.assert_allclose(matrix, carrier_amplitude * np.eye(3) / np.sqrt(3), atol=1e-15)
                    np.testing.assert_allclose(rotation @ matrix @ rotation.conj().T, matrix, atol=1e-15)
                self.assertEqual(undo_tau_singlet_transition(event, scale=scale), (
                    amplitudes, fine_word, records, down, antiup, pair, neutrino,
                ))
                phase_shifted = dict(event.pair_coefficients)
                phase_shifted[((1, 0), (1, 7))] *= -1
                with self.assertRaisesRegex(ValueError, 'coherent singlet'):
                    undo_tau_singlet_transition(event._replace(pair_coefficients=phase_shifted), scale=scale)

    def test_tau_vertex_colour_intertwiner_is_unique_and_axis_rotation_cannot_prepare_it(self) -> None:
        # ColourConfinement uses a diagonal cube-root phase and a cyclic
        # permutation. On a quark–antiquark coefficient matrix they act by conjugation.
        omega = np.exp(2j * np.pi / 3)
        diagonal = np.diag([1, omega, omega**2])
        cycle = np.roll(np.eye(3), 1, axis=0)
        equations = np.vstack([np.kron(frame, frame.conj()) - np.eye(9) for frame in (diagonal, cycle)])
        singlet = np.eye(3).ravel() / np.sqrt(3)
        self.assertEqual(np.linalg.matrix_rank(equations, tol=1e-12), 8)
        np.testing.assert_allclose(equations @ singlet, 0, atol=1e-14)

        _, single_axis = rotate_flavor_amplitudes({(0, 0): 1 + 0j}, {}, 0.6 + 0.2j)
        self.assertEqual(set(single_axis), {(0, 0)})
        emitted = np.array([single_axis.get((left, right), 0) for left in range(3) for right in range(3)])
        self.assertGreater(np.linalg.norm(equations @ emitted), 0.5)

    def test_tau_vertex_rotation_on_supplied_singlet_port_reverses_through_handoff(self) -> None:
        # Independent of Lean's current normalization, this supplied test
        # coupling rotates between scalar ports in a fixed singlet sector.
        mixing = 0.6 + 0.2j
        coefficients = {(0, 7): 0.31 + 0.72j, (5, 2): -0.42j}
        retained, emitted = rotate_flavor_amplitudes(coefficients, {}, mixing)
        self.assertAlmostEqual(sum(abs(a)**2 for a in (*retained.values(), *emitted.values())),
                               sum(abs(a)**2 for a in coefficients.values()))

        plus, minus = LIVE_CARRIERS
        parent = {1: {plus: 0.2 + 0.3j}, 0: {minus: -0.1j}}
        down = WireLabel(0, 'down', False, 3)
        antiup = WireLabel(0, 'up', True, 4)
        event = sample_timed_tau_singlet_transition(
            parent, -23, (3, 5, 7), rng=Random(43), refresh_seconds=1e-16, down_wire=down, antiup_wire=antiup,
            pair_amplitudes=emitted, tau_neutrino_start='tau neutrino packet', scale=6,
        )
        recovered = undo_tau_singlet_transition(event, scale=6)
        self.assertEqual(recovered, (parent, -23, (3, 5, 7), down, antiup, emitted, 'tau neutrino packet'))
        restored, restored_empty = rotate_flavor_amplitudes(retained, recovered[5], -mixing)
        for mode, coefficient in coefficients.items():
            np.testing.assert_allclose(restored[mode], coefficient, atol=1e-15, rtol=0)
            np.testing.assert_allclose(restored_empty[mode], 0, atol=1e-15, rtol=0)

    def test_lean_handoff_split_keeps_parent_and_every_fresh_singlet_slot(self) -> None:
        for dressed, expected_cost in ((False, 6.34349e-11), (True, 6.33120e-11)):
            with self.subTest(dressed=dressed):
                self.assertAlmostEqual(tau_nonstrange_tick_cost(dressed=dressed), expected_cost, delta=5e-17)
                self._check_tau_nonstrange_handoff_round_trip(dressed=dressed)

    def _check_tau_nonstrange_handoff_round_trip(self, *, dressed: bool) -> None:
        # The inclusive width sets the split cost. The singlet port is supplied.
        cost = tau_nonstrange_tick_cost(dressed=dressed)
        survival = exp(-cost / 2)
        transfer = sqrt(-expm1(-cost))
        coefficients = {(0, 7): 0.31 + 0.72j, (5, 2): -0.42j}
        retained = coefficients
        plus, minus = LIVE_CARRIERS
        parent = {1: {plus: 0.2 + 0.3j}, 0: {minus: -0.1j}}
        down = WireLabel(0, 'down', False, 3)
        antiup = WireLabel(0, 'up', True, 4)
        slots = []
        for refresh in range(1, 4):
            retained, emitted = split_tau_nonstrange_amplitudes(retained, {}, dressed=dressed)
            neutrino = ('tau neutrino slot', refresh)
            event = tau_singlet_transition(
                parent, -23, (3, 5, 7), refresh=refresh, down_wire=down, antiup_wire=antiup,
                pair_amplitudes=emitted, tau_neutrino_start=neutrino, scale=6,
            )
            self.assertEqual(event.refresh, refresh)
            for mode, coefficient in coefficients.items():
                np.testing.assert_allclose(retained[mode], survival**refresh * coefficient, atol=1e-15, rtol=0)
                np.testing.assert_allclose(emitted[mode], transfer * survival**(refresh - 1) * coefficient,
                                           atol=0, rtol=1e-14)
            slots.append((event, emitted, neutrino))

        parent_norm = sum(abs(a)**2 for a in retained.values())
        emitted_norm = sum(abs(a)**2 for event, _, _ in slots for a in event.pair_amplitudes.values())
        self.assertAlmostEqual(parent_norm + emitted_norm, sum(abs(a)**2 for a in coefficients.values()))

        # Suppressing the newest slot changes the predecessor of the same
        # retained parent. The inverse consumes the slots in reverse tick order.
        missing_slot, _ = split_tau_nonstrange_amplitudes(retained, {}, dressed=dressed, reverse=True)
        for event, emitted, neutrino in reversed(slots):
            recovered = undo_tau_singlet_transition(event, scale=6)
            self.assertEqual(recovered, (parent, -23, (3, 5, 7), down, antiup, emitted, neutrino))
            retained, empty = split_tau_nonstrange_amplitudes(retained, recovered[5], dressed=dressed, reverse=True)
            if event.refresh == len(slots):
                np.testing.assert_allclose(retained[0, 7] - missing_slot[0, 7], transfer * emitted[0, 7],
                                           atol=2e-16, rtol=0)
            np.testing.assert_allclose(list(empty.values()), 0, atol=1e-15, rtol=0)
        for mode, coefficient in coefficients.items():
            np.testing.assert_allclose(retained[mode], coefficient, atol=1e-15, rtol=0)

    def test_bottom_lifetime_uses_paper_iv_ckm_and_nine_exits(self) -> None:
        # The raw CKM matrix has rows (u, c, t) and columns (d, s, b).
        vcb = abs(ckm_matrix()[1, 2])
        self.assertAlmostEqual(vcb, dimensional_promotion_amplitude(), places=14)
        rate = weak_decay_rate(4183.0, exit_channels=9, ckm_abs_squared=vcb**2)
        self.assertAlmostEqual(1e12 / rate, 1.46890, delta=0.00001)

        rounded_rate = weak_decay_rate(4183.0, exit_channels=9, ckm_abs_squared=0.041**2)
        self.assertAlmostEqual(1e12 / rounded_rate, 1.49, delta=0.005)

        refresh_seconds = 1e-16
        expected = refresh_seconds / -expm1(-rate * refresh_seconds)
        rng = Random(43)
        count = 20_000
        samples = [sample_decay_refresh(rng, rate_per_second=rate, refresh_seconds=refresh_seconds)
                   for _ in range(count)]
        observed = refresh_seconds * fsum(samples) / count
        self.assertAlmostEqual(observed, expected, delta=4 * expected / count**0.5)

    def test_charm_phase_space_factor_for_table_ii_lifetime(self) -> None:
        vcs = abs(ckm_matrix()[1, 1])
        self.assertAlmostEqual(vcs, 0.97365304, places=8)
        channel = {'mass_mev': 1273.0, 'exit_channels': 5, 'ckm_abs_squared': vcs**2}
        unsuppressed_rate = weak_decay_rate(**channel)
        table_lifetime = 1.84e-12
        phase_space = 1 / (unsuppressed_rate * table_lifetime)
        self.assertAlmostEqual(phase_space, 0.99084102, places=8)
        self.assertAlmostEqual(1e12 / weak_decay_rate(**channel, phase_space_factor=phase_space), 1.84, places=12)

    def test_charged_kaon_phase_space_factor_for_table_ii_lifetime(self) -> None:
        vus = abs(ckm_matrix()[0, 1])
        self.assertAlmostEqual(vus, 0.22439802, places=8)
        channel = {'mass_mev': 493.6, 'exit_channels': 1, 'ckm_abs_squared': vus**2}
        unsuppressed_rate = weak_decay_rate(**channel)
        paper_lifetime = 3.25e-8
        phase_space = 1 / (unsuppressed_rate * paper_lifetime)
        self.assertAlmostEqual(phase_space, 0.60248347, places=8)
        self.assertAlmostEqual(1e9 / weak_decay_rate(**channel, phase_space_factor=phase_space), 32.5, places=12)

    def test_neutron_table_ii_lifetime_exceeds_unsuppressed_rate(self) -> None:
        vud = abs(ckm_matrix()[0, 0])
        self.assertAlmostEqual(vud, 0.97449090, places=8)
        channel = {'mass_mev': 1.29, 'exit_channels': 1, 'ckm_abs_squared': vud**2}
        unsuppressed_rate = weak_decay_rate(**channel)
        self.assertAlmostEqual(1 / unsuppressed_rate, 8516.05, delta=0.01)

        table_lifetime_seconds = 842
        required_factor = 1 / (unsuppressed_rate * table_lifetime_seconds)
        self.assertAlmostEqual(required_factor, 10.11407224, places=8)
        with self.assertRaisesRegex(ValueError, 'phase-space factor'):
            weak_decay_rate(**channel, phase_space_factor=required_factor)
