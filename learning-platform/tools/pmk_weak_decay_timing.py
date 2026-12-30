"""Paper V Eq. 19: proper-time weak decay rates relative to the muon."""

from math import isfinite

from pmk_muon_decay_timing import MUON_DECAY_RATE_PER_SECOND, PAPER_V_MUON_MASS_MEV


def weak_decay_rate(
    mass_mev: float, *, exit_channels: int, ckm_abs_squared: float = 1.0, phase_space_factor: float = 1.0,
    muon_mass_mev: float = PAPER_V_MUON_MASS_MEV, muon_rate_per_second: float = MUON_DECAY_RATE_PER_SECOND,
) -> float:
    """Apply Eq. 19 to equivalent exit channels with one CKM and phase-space factor.

    Mass is the payload scale M in the paper. For groups with different
    factors, compute their rates separately and sum them before sampling.
    The phase-space factor is supplied for the specified exits.
    """
    if not all(isfinite(value) and value > 0 for value in (mass_mev, muon_mass_mev, muon_rate_per_second)):
        raise ValueError('Masses and the reference muon rate must be finite and positive.')
    if not isinstance(exit_channels, int) or exit_channels < 0:
        raise ValueError('Exit channels must be a nonnegative integer.')
    if not 0 <= ckm_abs_squared <= 1 or not 0 <= phase_space_factor <= 1:
        raise ValueError('The squared CKM magnitude and phase-space factor must lie in [0, 1].')
    if exit_channels == 0 or ckm_abs_squared == 0 or phase_space_factor == 0:
        return 0.0
    return muon_rate_per_second * (mass_mev / muon_mass_mev)**5 * ckm_abs_squared * exit_channels * phase_space_factor
