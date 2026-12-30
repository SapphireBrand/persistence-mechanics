from itertools import product
from math import exp, expm1, sqrt
from random import Random
from unittest import TestCase

from pmk_actual_root_repair import LIVE_CARRIERS, RECORD_CARRIERS
from pmk_charged_pion_timing import CHARGED_PION_RATES, sample_charged_pion_decay_refresh
from pmk_muon_decay import PositiveMuonDecay, muon_decay
from pmk_muon_decay_timing import MUON_DECAY_RATE_PER_SECOND, sample_muon_decay_refresh
from pmk_pion_muon_chain import sample_timed_pion_muon_chain, undo_pion_muon_chain
from pmk_pion_route import prepare_pion_component
from pmk_pion_transition import ChargedPionState
from pmk_wire_schedule import WireLabel


class PionMuonChainTests(TestCase):
    def test_chain_uses_sequential_timers_and_recovers_the_pion_exactly(self) -> None:
        dt = 1e-10
        boundary = {0: {RECORD_CARRIERS[0]: -0.25j}, 1: {LIVE_CARRIERS[0]: 0.5 + 1j}}
        spinor, prompt_start = (0.6 + 0.2j, -0.1j), ('nu_mu', 7)
        settings = {'pion_scale': 5, 'muon_scale': 7, 'colour_exchange': (0, 2), 'phase_quarters': 3}
        for active, fifo, seed in product((False, True), ((), (7, -4, 6)), (1, 17)):
            up, anti = WireLabel(1, 'up', active, 3), WireLabel(1, 'down', not active, 6)
            component = prepare_pion_component(up, anti, {(1, 6): 0.75j, (5, 2): -0.5 + 0.25j})
            pion = ChargedPionState(component, ('binding line', (1 - 2j, 0.125j)))
            expected_rng = Random(seed)
            pion_refresh = sample_charged_pion_decay_refresh(expected_rng, refresh_seconds=dt)
            muon_wait = sample_muon_decay_refresh(expected_rng, refresh_seconds=dt)
            event = sample_timed_pion_muon_chain(
                pion, boundary, -17, fifo, rng=Random(seed), refresh_seconds=dt, positive_muon_spinor=spinor,
                muon_neutrino_start=prompt_start, **settings,
            )
            self.assertEqual((event.pion_refresh, event.muon_wait_refreshes, event.muon_refresh),
                             (pion_refresh, muon_wait, pion_refresh + muon_wait))
            self.assertGreater(event.muon_refresh, event.pion_refresh)
            self.assertEqual(event.prompt_neutrino, ('muon neutrino', 0, prompt_start))
            expected_decay = PositiveMuonDecay(*muon_decay(
                spinor, -4, (-4, 6, 3) if fifo else (), scale=settings['muon_scale'],
            ))
            self.assertEqual(event.muon_decay.decay, expected_decay)
            self.assertIsNone(event.muon_decay.daughter_starts)
            self.assertEqual(event.pion_outgoing_record, 7 if fifo else 3)
            self.assertEqual(undo_pion_muon_chain(event, **settings),
                             (pion, boundary, -17, fifo, spinor, prompt_start))

    def test_both_chain_clock_lifetimes(self) -> None:
        dt, samples = 1e-10, 250_000
        rng = Random(2026)
        pion_total = muon_total = 0
        for _ in range(samples):
            pion_total += sample_charged_pion_decay_refresh(rng, refresh_seconds=dt)
            muon_total += sample_muon_decay_refresh(rng, refresh_seconds=dt)
        for total, rate in ((pion_total, CHARGED_PION_RATES.total_per_second),
                            (muon_total, MUON_DECAY_RATE_PER_SECOND)):
            hazard = dt * rate
            expected = dt / -expm1(-hazard)
            error = expected * sqrt(exp(-hazard) / samples)
            self.assertAlmostEqual(dt * total / samples, expected, delta=5 * error)
