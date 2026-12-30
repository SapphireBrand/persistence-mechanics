"""One selected muon decay channel from Paper V, VI.B–C and XI.B–D.

The crossing moves the spinor and preserves the supplied latency word in
its coarse value and FIFO records. The output spin state is the electron
spinor tensored with a neutrino-pair singlet. This is a prototype choice
for the spin coupling. The live carrier labels encode a spin basis here.
"""

from math import cos, fsum, pi, sin, sqrt
from random import Random
from typing import Generic, NamedTuple

from pmk_actual_root_repair import LIVE_CARRIERS
from pmk_interface_crossing import InterfaceCrossing, interface_crossing, undo_interface_crossing
from pmk_meson_handoff import Start


Spinor = tuple[complex, complex]  # up, down in a common spin frame
SENDER, RECEIVER = 1, 0
MUON_MASS_MEV = 105.6583755
ELECTRON_MASS_MEV = 0.51099895


class Lepton(NamedTuple):
    name: str
    charge: int  # units of the positive elementary charge
    color: str
    twice_spin: int


MUON = Lepton('muon', -1, 'singlet', 1)
PRODUCTS = (
    Lepton('electron', -1, 'singlet', 1),
    Lepton('muon neutrino', 0, 'singlet', 1),
    Lepton('electron antineutrino', 0, 'singlet', 1),
)
POSITIVE_MUON_PRODUCTS = (
    Lepton('positron', 1, 'singlet', 1),
    Lepton('muon antineutrino', 0, 'singlet', 1),
    Lepton('electron neutrino', 0, 'singlet', 1),
)


class MuonDecay(NamedTuple):
    electron_spinor: Spinor
    coarse_word: int
    outgoing_record: int
    records: tuple[int, ...]

    @property
    def products(self) -> tuple[Lepton, Lepton, Lepton]:
        return PRODUCTS

    def spin_amplitudes(self) -> dict[tuple[int, int, int], complex]:
        """Expand the product spin state in twice-J_z labels in product order."""
        return {
            (electron, neutrino, -neutrino): neutrino * amplitude / sqrt(2)
            for electron, amplitude in zip((1, -1), self.electron_spinor, strict=True)
            for neutrino in (1, -1)
        }


class PositiveMuonDecay(MuonDecay):
    __slots__ = ()

    @property
    def products(self) -> tuple[Lepton, Lepton, Lepton]:
        return POSITIVE_MUON_PRODUCTS

    @property
    def positron_spinor(self) -> Spinor:
        return self.electron_spinor


def muon_decay(
    muon_spinor: Spinor, fine_word: int, records: tuple[int, ...], *, scale: int,
) -> MuonDecay:
    """Execute the selected channel and keep both boundary and buffered records."""
    source = dict(zip(LIVE_CARRIERS, muon_spinor, strict=True))
    crossing = interface_crossing(
        {SENDER: source, RECEIVER: {}}, fine_word, records, scale=scale, exchange=False,
    )
    plus, minus = LIVE_CARRIERS
    arrived = crossing.amplitudes[RECEIVER]
    return MuonDecay((arrived[plus], arrived[minus]), crossing.coarse_word,
                     crossing.outgoing_record, crossing.records)


def undo_muon_decay(decay: MuonDecay, *, scale: int) -> tuple[Spinor, int, tuple[int, ...]]:
    """Reverse the crossing on this channel's factorized output state."""
    receiver = dict(zip(LIVE_CARRIERS, decay.electron_spinor, strict=True))
    crossing = InterfaceCrossing(
        {SENDER: {}, RECEIVER: receiver}, decay.coarse_word, decay.outgoing_record, decay.records,
    )
    amplitudes, fine_word, records = undo_interface_crossing(crossing, scale=scale, exchange=False)
    plus, minus = LIVE_CARRIERS
    restored = amplitudes[SENDER]
    return (restored[plus], restored[minus]), fine_word, records


class FourMomentum(NamedTuple):
    energy: float
    px: float
    py: float
    pz: float

    @property
    def mass_squared(self) -> float:
        return fsum((self.energy**2, -self.px**2, -self.py**2, -self.pz**2))


class MuonDaughterStarts(NamedTuple, Generic[Start]):
    """Supplied records in the same order as the charge-specific products."""

    charged_lepton: Start
    muon_flavour_neutrino: Start
    electron_flavour_neutrino: Start


class MuonDecayEvent(NamedTuple, Generic[Start]):
    decay: MuonDecay
    daughter_starts: MuonDaughterStarts[Start] | None = None


class PositiveMuonDecayEvent(NamedTuple, Generic[Start]):
    decay: PositiveMuonDecay
    daughter_starts: MuonDaughterStarts[Start] | None = None


def isotropic_direction(rng: Random) -> tuple[float, float, float]:
    z = rng.uniform(-1.0, 1.0)
    azimuth = rng.uniform(0.0, 2 * pi)
    transverse = sqrt((1 - z) * (1 + z))
    return transverse * cos(azimuth), transverse * sin(azimuth), z


def undo_muon_decay_event(
    event: MuonDecayEvent[Start] | PositiveMuonDecayEvent[Start], *, scale: int,
) -> tuple[Spinor, int, tuple[int, ...], MuonDaughterStarts[Start] | None]:
    """Restore the crossing inputs and return the supplied daughter starts."""
    return (*undo_muon_decay(event.decay, scale=scale), event.daughter_starts)
