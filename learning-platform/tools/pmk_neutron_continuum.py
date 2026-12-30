"""Port of the Lean neutron continuum and pion-cloud calculation.

The default uses Lean's tabulated cloud. The confined cube can supply a
recalculated cloud while keeping the same phase-space integral and timer.
"""

from functools import cache
from math import pi, sqrt
from random import Random

from pmk_carrier_pion_cloud import CarrierPionCloud, carrier_pion_cloud
from pmk_ckm import ckm_matrix
from pmk_flavor_crossing import PAPER_VACUUM_IMPEDANCE
from pmk_muon_decay_timing import sample_decay_refresh
from pmk_nucleon_spin_flavour import NEUTRON, project_neutron


ELECTRON_MASS_MEV = 0.51099895069  # E8Substrate.SIUnits
ELECTRON_TIME_SECONDS = 197.3269804593024659 / (ELECTRON_MASS_MEV * 299792458e15)
INNER_RADIATIVE_CORRECTION = 0.02467
CKM_DRESSING_SQUARED = 515 / 516
NEUTRON_RADIATIVE_INTEGRAL = 1.717128983844162
LEAN_NEUTRON_CLOUD = CarrierPionCloud(0.826, 0.692, 613.2, 331.2, 184.7)


def _vev_in_electron_units() -> float:
    """ElectroweakE8.vevRatio using the project's vacuum impedance."""
    alpha = 1 / PAPER_VACUUM_IMPEDANCE
    dimension, boundary, symmetry, period, capacity, embedding_load = 4, 2, 5, 43, 16, 31
    bare_yukawa = 1 / (embedding_load * (dimension + boundary) * period**2)
    effective_dimension = dimension + boundary / (dimension * pi)
    baseline = boundary * period**2 - (capacity + dimension * period)
    return (baseline / alpha * (1 + alpha / effective_dimension)
            * (1 - bare_yukawa / (symmetry - boundary)))


def neutron_pion_cloud(*, spacing_fm: float | None = None, angular_order: int | None = None) -> CarrierPionCloud:
    """Compute the lattice inputs at the neutron model's pion decay constant."""
    f_pi_mev = _vev_in_electron_units() * ELECTRON_MASS_MEV / (43**2 + 43 - 2)
    return carrier_pion_cloud(f_pi_mev, spacing_fm=spacing_fm, angular_order=angular_order)


def neutron_axial_coupling(cloud: CarrierPionCloud | None = None) -> float:
    """Dress the canonical AxialCount projection using the selected cloud."""
    if cloud is None:
        cloud = LEAN_NEUTRON_CLOUD
    spin_flavor = float(project_neutron(NEUTRON).axial / 4)
    j_nn, j_nd, j_dd = cloud.j_nn, cloud.j_nd, cloud.j_dd
    bracket = (125 / 1728 * j_nn + 2 * (10 / 27) * j_nd + (25 / 54) * j_dd
               - spin_flavor * ((25 / 16) * j_nn + 2 * j_dd))
    f_pi_mev = _vev_in_electron_units() * ELECTRON_MASS_MEV / (43**2 + 43 - 2)
    return 4 * cloud.spin_fraction * (spin_flavor + 8 * bracket / (3 * f_pi_mev**2))


@cache
def neutron_continuum_rate(cloud: CarrierPionCloud | None = None) -> float:
    """Return the complete continuum rate using the supplied or tabulated cloud."""
    vev = _vev_in_electron_units()
    fermi = 1 / (sqrt(2) * vev**2)
    axial = 1 + 3 * neutron_axial_coupling(cloud)**2
    vud = float(abs(ckm_matrix()[0, 0]))
    normalization = CKM_DRESSING_SQUARED * vud**2 * (1 + INNER_RADIATIVE_CORRECTION)
    return fermi**2 * normalization * axial * NEUTRON_RADIATIVE_INTEGRAL / (2 * pi**3 * ELECTRON_TIME_SECONDS)


def sample_neutron_decay_refresh(rng: Random, *, refresh_seconds: float, cloud: CarrierPionCloud | None = None) -> int:
    """Sample the first successful refresh for an eligible continuum neutron."""
    refresh = sample_decay_refresh(
        rng, rate_per_second=neutron_continuum_rate(cloud), refresh_seconds=refresh_seconds,
    )
    assert refresh is not None
    return refresh
