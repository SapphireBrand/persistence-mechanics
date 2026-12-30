"""Two exact charge comparisons followed by HeavyFlipControl insertion.

This is the clean-record macro for a wire label. The two visits take
supplied unit seeds in separate record banks. The direct path uses glue
address zero. The comparison phases and their order come from Lean;
physical pulse durations and service slots belong to the scheduler.
"""

from typing import NamedTuple

from pmk_actual_root_repair import Carrier, reflect_01, root_pulse


class Wire(NamedTuple):
    glue_address: int
    active: bool
    signed_axis: int
    carrier_address: int


class Record(NamedTuple):
    lepton: bool
    position: bool


class ChargeVisit(NamedTuple):
    half_turns: int
    flag: bool
    amplitudes: dict[Carrier, complex]


class HeavyRecordResult(NamedTuple):
    wire: Wire
    record: Record
    position_visit: ChargeVisit | None
    sector_visit: ChargeVisit | None


def _record_partner(seed: Carrier) -> Carrier:
    reflected = reflect_01(seed)
    if seed == reflected or sum((coordinate - 2)**2 for coordinate in seed) != 4:
        raise ValueError('The record seed must be a minimal carrier moved by the reflection.')
    return reflected


def _write_bit(seed: Carrier, half_turns: int) -> ChargeVisit:
    """Run the quarter pulse, exact electric kick, and inverse quarter pulse."""
    reflected = _record_partner(seed)
    flag = bool(half_turns % 2)
    first, second = root_pulse((1, 0), -1j)
    kick = -1 if flag else 1
    first, second = root_pulse((first, kick * second), 1j)
    return ChargeVisit(half_turns, flag, {seed: first, reflected: second})


def controlled_insertion(wire: Wire, record: Record, selected: Record) -> Wire:
    """Exchange the wall endpoints on the direct path when the record matches."""
    if wire.glue_address == 0 and record == selected:
        return Wire(wire.glue_address, not wire.active, wire.signed_axis, wire.carrier_address)
    return wire


def _charge_thirds(signed_axis: int) -> int:
    return (0 if signed_axis < 2 else 2) - 3 * (signed_axis % 2)


def write_position_record(signed_axis: int, seed: Carrier) -> ChargeVisit:
    """Write the position bit using the carrier's electric charge in thirds."""
    return _write_bit(seed, _charge_thirds(signed_axis))


def position_from_doublet(
    signed_axis: int, seed: Carrier, *, plus: complex, minus: complex,
) -> ChargeVisit:
    """Encode the static-wall readout ports in the existing two-carrier position chart."""
    charge_thirds = _charge_thirds(signed_axis)
    flag = bool(charge_thirds % 2)
    if (plus, minus) != (int(not flag), int(flag)):
        raise ValueError('The static doublet readout does not match the position chart.')
    reflected = _record_partner(seed)
    # The written port of the two-quarter electric circuit has phase -i.
    return ChargeVisit(charge_thirds, flag, {seed: plus, reflected: -1j * minus})


def write_sector_record(
    position_visit: ChargeVisit, seed: Carrier, *, colour_reference: bool,
) -> tuple[ChargeVisit, Record]:
    """Use the first visit's position bit to set the sector reference charge."""
    reference_thirds = (2 if colour_reference else 0) - 3 * position_visit.flag
    sector_visit = _write_bit(seed, (position_visit.half_turns - reference_thirds) // 2)
    lepton = sector_visit.flag if colour_reference else not sector_visit.flag
    return sector_visit, Record(lepton, position_visit.flag)


def heavy_record_writer(
    wire: Wire, selected: Record, *, position_seed: Carrier, sector_seed: Carrier,
    colour_reference: bool = True,
) -> HeavyRecordResult:
    """Run the two ordered visits and use their decoded record for insertion."""
    if not (0 <= wire.glue_address < 3 and 0 <= wire.signed_axis < 8
            and 0 <= wire.carrier_address < 8):
        raise ValueError('Expected glue address 0–2 and signed-axis and carrier addresses 0–7.')
    if wire.glue_address != 0:
        return HeavyRecordResult(wire, Record(False, False), None, None)

    # The signed axis determines 3Q in integer units. Axis zero is lepton;
    # the other axes are the three quark colours, each with both positions.
    position_visit = write_position_record(wire.signed_axis, position_seed)
    sector_visit, record = write_sector_record(position_visit, sector_seed, colour_reference=colour_reference)
    return HeavyRecordResult(controlled_insertion(wire, record, selected), record,
                             position_visit, sector_visit)
