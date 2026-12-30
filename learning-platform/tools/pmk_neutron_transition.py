"""Reversible neutron handoff to three supplied daughter records.

The continuum timer schedules the handoff. The proton, electron and
electron-antineutrino records come from the caller, as in Lean's
NeutronTransition. The boundary inverse retains all three starts.
"""

from collections.abc import Mapping
from math import sqrt
from random import Random
from typing import Generic, NamedTuple

from pmk_actual_root_repair import Carrier
from pmk_carrier_pion_cloud import CarrierPionCloud
from pmk_interface_crossing import InterfaceCrossing, interface_crossing, undo_interface_crossing
from pmk_meson_handoff import LightProduct, Start
from pmk_neutron_continuum import sample_neutron_decay_refresh
from pmk_neutron_route import NeutronState, neutron_route
from pmk_nucleon_spin_flavour import SpinFlavourProjection, Vector, project_neutron, undo_spin_flavour_projection
from pmk_proton_route import ProtonState, proton_route
from pmk_walk_reference_protocol import Amplitudes


_DAUGHTERS = (('proton', 1), ('electron', -1), ('electron antineutrino', 0))


class NeutronProducts(NamedTuple, Generic[Start]):
    proton: LightProduct[Start]
    electron: LightProduct[Start]
    electron_antineutrino: LightProduct[Start]


class NeutronTransition(NamedTuple, Generic[Start]):
    crossing: InterfaceCrossing
    products: NeutronProducts[Start]


class NeutronConstituentHandoff(NamedTuple):
    neutron: NeutronState
    down_leg: int
    colour_exchange: tuple[int, int]


class ConstituentNeutronTransition(NamedTuple, Generic[Start]):
    crossing: InterfaceCrossing
    products: NeutronProducts[Start]
    proton: ProtonState
    changed_leg: int
    colour_exchange: tuple[int, int]


class CoherentNeutronConstituentHandoff(NamedTuple):
    neutron: NeutronState
    colour_exchange: tuple[int, int]


class CoherentProton(NamedTuple):
    """Ordered flavour components of the raw sum of one-body raises."""

    components: tuple[ProtonState, ProtonState]

    @property
    def normalization(self) -> float:
        """Common scale for two orthogonal terms from one ordered neutron input."""
        return 1 / sqrt(2)


class CoherentNeutronTransition(NamedTuple, Generic[Start]):
    crossing: InterfaceCrossing
    products: NeutronProducts[Start]
    proton: CoherentProton
    colour_exchange: tuple[int, int]


class SpinFlavourNeutronHandoff(NamedTuple):
    neutron: NeutronState
    colour_exchange: tuple[int, int]
    spin_flavour: Vector


class SpinFlavourNeutronTransition(NamedTuple, Generic[Start]):
    crossing: InterfaceCrossing
    products: NeutronProducts[Start]
    proton: CoherentProton
    colour_exchange: tuple[int, int]
    projection: SpinFlavourProjection


class SpinFlavourNeutronState(NamedTuple):
    neutron: NeutronState
    spin_flavour: Vector


ConstituentInput = NeutronConstituentHandoff | CoherentNeutronConstituentHandoff | SpinFlavourNeutronHandoff
BetaTransition = (NeutronTransition[Start] | ConstituentNeutronTransition[Start]
                  | CoherentNeutronTransition[Start] | SpinFlavourNeutronTransition[Start])


class TimedNeutronTransition(NamedTuple, Generic[Start]):
    refresh: int
    transition: BetaTransition[Start]


def _raise_down_leg(neutron: NeutronState, leg: int) -> ProtonState:
    wires = tuple(wire._replace(protocol='up') if index == leg else wire for index, wire in enumerate(neutron.wires))
    return ProtonState(wires, neutron.positions, dict(neutron.amplitudes))


def _undo_constituent_raise(proton: ProtonState, leg: int, colour_exchange: tuple[int, int]) -> NeutronState:
    if leg not in range(3) or proton.wires[leg].protocol != 'up':
        raise ValueError('The inverse raise requires an up constituent on the changed leg.')
    restored = proton_route(proton, colour_exchange=colour_exchange)
    wires = tuple(wire._replace(protocol='down') if index == leg else wire
                  for index, wire in enumerate(restored.wires))
    return NeutronState(wires, restored.positions, restored.amplitudes)


def _undo_coherent_raise(proton: CoherentProton, colour_exchange: tuple[int, int]) -> NeutronState:
    first, second = proton.components
    first_up = {index for index, wire in enumerate(first.wires) if wire.protocol == 'up'}
    second_up = {index for index, wire in enumerate(second.wires) if wire.protocol == 'up'}
    first_raised, second_raised = first_up - second_up, second_up - first_up
    if len(first_raised) != 1 or len(second_raised) != 1:
        raise ValueError('The coherent proton requires two distinct one-body raises.')
    left = _undo_constituent_raise(first, next(iter(first_raised)), colour_exchange)
    right = _undo_constituent_raise(second, next(iter(second_raised)), colour_exchange)
    if left != right:
        raise ValueError('The two proton terms must agree on the full neutron state.')
    return left


def neutron_transition(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    products: NeutronProducts[Start], *, scale: int, constituents: ConstituentInput | None = None,
) -> BetaTransition[Start]:
    """Cross with the supplied daughter starts and optional constituent raising."""
    if sum(product.charge for product in products) != 0:
        raise ValueError('The neutron products must conserve electric charge.')
    if tuple((product.name, product.charge) for product in products) != _DAUGHTERS:
        raise ValueError('Expected the proton, electron, and electron antineutrino records in that order.')
    crossing = interface_crossing(amplitudes, fine_word, records, scale=scale, exchange=False)
    if constituents is None:
        return NeutronTransition(crossing, products)
    if isinstance(constituents, (CoherentNeutronConstituentHandoff, SpinFlavourNeutronHandoff)):
        crossed = neutron_route(constituents.neutron, colour_exchange=constituents.colour_exchange)
        components = tuple(_raise_down_leg(crossed, leg) for leg, wire in enumerate(crossed.wires)
                           if wire.protocol == 'down')
        proton = CoherentProton(components)
        if isinstance(constituents, SpinFlavourNeutronHandoff):
            projection = project_neutron(constituents.spin_flavour)
            return SpinFlavourNeutronTransition(crossing, products, proton, constituents.colour_exchange, projection)
        return CoherentNeutronTransition(crossing, products, proton, constituents.colour_exchange)
    neutron, changed_leg, colour_exchange = constituents
    if changed_leg not in range(3) or neutron.wires[changed_leg].protocol != 'down':
        raise ValueError('The selected beta-decay leg must be a down constituent.')
    crossed = neutron_route(neutron, colour_exchange=colour_exchange)
    proton = _raise_down_leg(crossed, changed_leg)
    return ConstituentNeutronTransition(crossing, products, proton, changed_leg, colour_exchange)


def undo_neutron_transition(
    transition: BetaTransition[Start], *, scale: int,
) -> (tuple[dict[int, dict[Carrier, complex]], int, tuple[int, ...], NeutronProducts[Start]]
      | tuple[dict[int, dict[Carrier, complex]], int, tuple[int, ...], NeutronProducts[Start],
              NeutronState | SpinFlavourNeutronState]):
    """Recover the packet, latency word, FIFO, products, and optional neutron wires."""
    restored = (*undo_interface_crossing(transition.crossing, scale=scale, exchange=False), transition.products)
    if isinstance(transition, SpinFlavourNeutronTransition):
        neutron = _undo_coherent_raise(transition.proton, transition.colour_exchange)
        spin_flavour = undo_spin_flavour_projection(transition.projection)
        return (*restored, SpinFlavourNeutronState(neutron, spin_flavour))
    if isinstance(transition, CoherentNeutronTransition):
        return (*restored, _undo_coherent_raise(transition.proton, transition.colour_exchange))
    if isinstance(transition, ConstituentNeutronTransition):
        return (*restored, _undo_constituent_raise(transition.proton, transition.changed_leg, transition.colour_exchange))
    return restored


def sample_timed_neutron_transition(
    amplitudes: Mapping[int, Amplitudes], fine_word: int, records: tuple[int, ...],
    products: NeutronProducts[Start], *, rng: Random, scale: int, refresh_seconds: float,
    constituents: ConstituentInput | None = None, cloud: CarrierPionCloud | None = None,
) -> TimedNeutronTransition[Start]:
    """Schedule the supplied daughter records with the continuum lifetime."""
    refresh = sample_neutron_decay_refresh(rng, refresh_seconds=refresh_seconds, cloud=cloud)
    transition = neutron_transition(amplitudes, fine_word, records, products, scale=scale, constituents=constituents)
    return TimedNeutronTransition(refresh, transition)
