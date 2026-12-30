"""Electron spectrum from the pinned Lean companion neutron_rc_certificate.py.

Energies and masses in these kernels are in electron-mass units. The
corrections describe the inclusive electron spectrum at first order.
"""

from math import atanh, expm1, log, pi, sqrt

from pmk_flavor_crossing import PAPER_VACUUM_IMPEDANCE


ALPHA = 1 / PAPER_VACUUM_IMPEDANCE
# Midpoints of the inputs enclosed by Lean's neutron_rc_certificate.py.
BETA_ENDPOINT_ELECTRON_UNITS = (2.530988555 + 2.530988656) / 2
PROTON_MASS_ELECTRON_UNITS = (1836.152673444 + 1836.152673445) / 2
_COULOMB_SCALE = 2 * pi * ALPHA


def _dilog(value: float) -> float:
    # The reflection makes the positive series converge with ratio <= 1/2.
    argument = min(value, 1 - value)
    series = 0.0
    for n in range(32, 0, -1):
        series = argument * (series + 1 / n**2)
    if value <= 0.5:
        return series
    return pi**2 / 6 - log(value) * log(argument) - series


def beta_spectrum_weights(
    energy: float, endpoint: float = BETA_ENDPOINT_ELECTRON_UNITS,
    proton_mass: float = PROTON_MASS_ELECTRON_UNITS,
) -> tuple[float, float, float]:
    """Return Born, Coulomb, and Coulomb-plus-outer-radiative densities."""
    if not 1 <= energy <= endpoint:
        raise ValueError('Electron energy must lie between its rest mass and the endpoint.')
    delta = endpoint - energy
    if delta == 0:
        return 0.0, 0.0, 0.0
    momentum = sqrt((energy - 1) * (energy + 1))
    beta = momentum / energy
    born = momentum * energy * delta**2
    if beta == 0:
        # p F(E) stays finite at threshold. Li2(2 beta/(1+beta))/beta -> 2.
        coulomb = _COULOMB_SCALE * energy**2 * delta**2
        sirlin = 3 * log(proton_mass) - 0.75 - 8 + 2 + delta**2 / 6
    else:
        coulomb = _COULOMB_SCALE * energy**2 * delta**2 / -expm1(-_COULOMB_SCALE / beta)
        rapidity = atanh(beta)
        ratio = rapidity / beta
        sirlin = (
            3 * log(proton_mass) - 0.75
            + 4 * (ratio - 1) * (delta / (3 * energy) - 1.5 + log(2 * delta))
            - 4 * _dilog(2 * beta / (1 + beta)) / beta
            + ratio * (2 * (1 + beta**2) + delta**2 / (6 * energy**2) - 4 * rapidity)
        )
    return born, coulomb, coulomb * (1 + ALPHA / (2 * pi) * sirlin)
