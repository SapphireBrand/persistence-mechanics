"""Lean's inclusive nonstrange tau width used in a logical singlet split.

The electronic normalization uses the midpoints of the two enclosures
published by e8p. TauHadronic's two CKM readings are both available.
The output register supplied to this split represents the whole nonstrange
channel. The width does not specify an exclusive hadronic final state or
a physical carrier address for the channel.
"""

from collections.abc import Mapping
from math import expm1, pi, sqrt

from pmk_charged_pion_timing import LEAN_ELECTRON_TIME_SECONDS
from pmk_ckm import ckm_matrix
from pmk_flavor_crossing import Mode, rotate_flavor_amplitudes


# ClockScale.recordTick is 1/Delta in electron time units, with Delta = 43.
LEAN_RECORD_TICK_SECONDS = LEAN_ELECTRON_TIME_SECONDS / 43

# TauLeptonic.universality_bounds and MuonDecay.muonLifetimeSeconds_bounds.
_TAU_TO_MUON_WIDTH = (1.3458e6 + 1.3461e6) / 2
_MUON_LIFETIME_SECONDS = (2.1969728e-6 + 2.1969821e-6) / 2
_TAU_ELECTRONIC_RATE = _TAU_TO_MUON_WIDTH / _MUON_LIFETIME_SECONDS

# TauHadronic.hMtau with alpha_s = 0.313, S_EW = 1.0197 and c_5 = 0.
_A_TAU = 0.313 / pi
_H_TAU = 1.0197 * (1 + _A_TAU + 5.20232 * _A_TAU**2 + 26.3659 * _A_TAU**3 + 127.079 * _A_TAU**4)
_RAW_VUD_SQUARED = float(abs(ckm_matrix()[0, 0])**2)
_CABIBBO_DRESSING_SQUARED = 515 / 516


def tau_nonstrange_rate(*, dressed: bool) -> float:
    """Return 3 h |V_ud|² Γ_e in inverse seconds, with colour counted once."""
    vud_squared = _RAW_VUD_SQUARED * (_CABIBBO_DRESSING_SQUARED if dressed else 1)
    return 3 * _H_TAU * vud_squared * _TAU_ELECTRONIC_RATE


def tau_nonstrange_tick_cost(*, dressed: bool) -> float:
    """Convert the width to the dimensionless cost of one Lean record tick."""
    return tau_nonstrange_rate(dressed=dressed) * LEAN_RECORD_TICK_SECONDS


def split_tau_nonstrange_amplitudes(
    parent: Mapping[Mode, complex], singlet: Mapping[Mode, complex], *, dressed: bool, reverse: bool = False,
) -> tuple[dict[Mode, complex], dict[Mode, complex]]:
    """Complete HandoffUpdate.ofWidth to a two-port rotation on supplied modes."""
    transfer = sqrt(-expm1(-tau_nonstrange_tick_cost(dressed=dressed)))
    return rotate_flavor_amplitudes(parent, singlet, -transfer if reverse else transfer)
