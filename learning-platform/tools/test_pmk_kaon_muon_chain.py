from itertools import product
from math import exp, expm1, sqrt
from random import Random
from unittest import TestCase

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS
from pmk_charged_kaon_route import prepare_charged_kaon
from pmk_kaon_muon_chain import KAON_MUON_RATE_PER_SECOND, sample_kaon_muon_refresh, sample_timed_kaon_muon_chain, undo_kaon_muon_chain
from pmk_kaon_transition import BoundChargedKaon
from pmk_meson_loop import prepare_colour_pair
from pmk_muon_decay_timing import MUON_DECAY_RATE_PER_SECOND, sample_muon_decay_refresh, sample_timed_positive_muon_decay_event
from pmk_wire_schedule import WireLabel


class KaonMuonChainTests(TestCase):
    def test_chain_passes_the_boundary_record_to_the_muon_and_reverses(self) -> None:
        dt = 1e-10
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        spinor, prompt = (0.6 + 0.2j, -0.1j), ('nu_mu', 7)
        retained = prepare_colour_pair({(2, 5): 0.125 - 0.5j, (3, 2): 0j, (1, 4): 0.25j})
        settings = {'kaon_scale': 5, 'muon_scale': 7, 'colour_exchange': (0, 2), 'phase_quarters': 3}
        for active, fifo, seed in product((False, True), ((), (7, -4, 6)), (1, 17)):
            up, antistrange = WireLabel(1, 'up', active, 3), WireLabel(0, 'down', not active, 6)
            state = prepare_charged_kaon(up, antistrange, {(2, 5): 0.75j, (5, 2): -0.5 + 0.25j, (7, 0): 0j})
            kaon = BoundChargedKaon(state._replace(retained=retained), tuple(range(7)), ('binding', 1j))
            rng = Random(seed)
            kaon_refresh = sample_kaon_muon_refresh(rng, refresh_seconds=dt)
            muon_wait, decay = sample_timed_positive_muon_decay_event(
                spinor, -4, (-4, 6, 3) if fifo else (), rng=rng, scale=7, refresh_seconds=dt,
            )
            chain = sample_timed_kaon_muon_chain(
                kaon, boundary, -17, fifo, rng=Random(seed), refresh_seconds=dt,
                positive_muon_spinor=spinor, muon_neutrino_start=prompt, **settings,
            )
            self.assertEqual((chain.kaon_refresh, chain.muon_wait_refreshes, chain.muon_refresh),
                             (kaon_refresh, muon_wait, kaon_refresh + muon_wait))
            self.assertGreater(chain.muon_refresh, chain.kaon_refresh)
            self.assertEqual(chain.prompt_neutrino, ('muon neutrino', 0, prompt))
            self.assertEqual(chain.muon_decay, decay)
            self.assertEqual(chain.kaon_outgoing_record, 7 if fifo else 3)
            restored, *rest = undo_kaon_muon_chain(chain, **settings)
            self.assertEqual(rest, [boundary, -17, fifo, spinor, prompt])
            self.assertEqual((restored.lines, restored.binding), (kaon.lines, kaon.binding))
            self.assertEqual((restored.constituents.up, restored.constituents.antistrange), (up, antistrange))
            if not active:
                self.assertEqual(restored, kaon)
            for initial, recovered in ((state.amplitudes, restored.constituents.amplitudes),
                                       (retained, restored.constituents.retained)):
                self.assertEqual(initial.keys(), recovered.keys())
                for mode in initial:
                    self.assertAlmostEqual(initial[mode], recovered[mode], places=14)

    def test_both_chain_clock_lifetimes(self) -> None:
        self.assertTrue(1.99692e-8 < 1 / KAON_MUON_RATE_PER_SECOND < 1.99700e-8)
        dt, trials = 1e-10, 250_000
        rng = Random(2026)
        kaon_total = muon_total = 0
        for _ in range(trials):
            kaon_total += sample_kaon_muon_refresh(rng, refresh_seconds=dt)
            muon_total += sample_muon_decay_refresh(rng, refresh_seconds=dt)
        for total, rate in ((kaon_total, KAON_MUON_RATE_PER_SECOND),
                            (muon_total, MUON_DECAY_RATE_PER_SECOND)):
            hazard = dt * rate
            expected = dt / -expm1(-hazard)
            error = expected * sqrt(exp(-hazard) / trials)
            self.assertAlmostEqual(dt * total / trials, expected, delta=5 * error)
