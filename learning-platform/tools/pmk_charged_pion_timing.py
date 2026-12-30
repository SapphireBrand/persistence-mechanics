"""Charged-pion clock from Lean's PionWidth and ChargedCurrentRate."""

from math import pi
from random import Random
from typing import Literal, NamedTuple

from pmk_muon_decay_timing import sample_decay_refresh


# Midpoints of the tight input bounds used in ChargedCurrentRate.pionBase_bounds
# and vud_sq_bounds. Masses and f_pi are in electron mass units, and Fermi is
# in inverse electron mass squared.
_PION_MASS = 273.132435
_MUON_MASS = 206.76827225
_PION_DECAY_CONSTANT = 254.94169925
LEAN_FERMI_ELECTRON_UNITS = 3.045648e-12
LEAN_ELECTRON_TIME_SECONDS = 1.288088665e-21
_VUD = 0.9744945
_Q_SQUARED = 515 / 516
_DELTA_PI = 0.0176


class ChargedPionRates(NamedTuple):
    electron_per_second: float
    muon_per_second: float

    @property
    def total_per_second(self) -> float:
        return self.electron_per_second + self.muon_per_second

    @property
    def lifetime_seconds(self) -> float:
        return 1 / self.total_per_second

    @property
    def electron_to_muon_ratio(self) -> float:
        return self.electron_per_second / self.muon_per_second


class ChargedPionDecaySelection(NamedTuple):
    refresh: int
    channel: Literal['electron', 'muon']


def _tree_rate(daughter_mass: float) -> float:
    phase_space = (1 - (daughter_mass / _PION_MASS)**2)**2
    width = LEAN_FERMI_ELECTRON_UNITS**2 * _PION_DECAY_CONSTANT**2 * _PION_MASS * daughter_mass**2 * phase_space / (8 * pi)
    return width / LEAN_ELECTRON_TIME_SECONDS


# ParticleChannels.pionChannels uses a tree-level electronic width and an
# inclusive muonic width. Apply the muonic factors once, in the muon branch.
CHARGED_PION_RATES = ChargedPionRates(
    _tree_rate(1), _tree_rate(_MUON_MASS) * _Q_SQUARED * _VUD**2 * (1 + _DELTA_PI),
)


def sample_charged_pion_decay_refresh(rng: Random, *, refresh_seconds: float) -> int:
    """Sample the total clock, also valid conditional on a chosen exit."""
    refresh = sample_decay_refresh(
        rng, rate_per_second=CHARGED_PION_RATES.total_per_second, refresh_seconds=refresh_seconds,
    )
    assert refresh is not None
    return refresh


def sample_charged_pion_decay_selection(rng: Random, *, refresh_seconds: float) -> ChargedPionDecaySelection:
    """Sample one clock from the sum of the rates, then choose the charged lepton."""
    rates = CHARGED_PION_RATES
    refresh = sample_charged_pion_decay_refresh(rng, refresh_seconds=refresh_seconds)
    electron_fraction = rates.electron_per_second / rates.total_per_second
    channel = 'electron' if rng.random() < electron_fraction else 'muon'
    return ChargedPionDecaySelection(refresh, channel)
