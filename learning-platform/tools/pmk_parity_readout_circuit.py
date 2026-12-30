"""The six-gate ParityReadoutCircuit.lean word on two data bits and a record.

The word XORs the input parity into the record and restores both data
bits. A clean record starts false. Each gate is an involution. These are
logical gates, with physical durations and service slots left to the
scheduler.
"""

from enum import Enum, auto

from pmk_cycle import exchange_ports


Bits = tuple[bool, bool, bool]


class Gate(Enum):
    VERTEX = auto()
    FLIP_0 = auto()
    FLIP_1 = auto()
    FLIP_2 = auto()
    EXCHANGE_01 = auto()


PARITY_READOUT_PROGRAM = (
    Gate.VERTEX,
    Gate.FLIP_0,
    Gate.FLIP_1,
    Gate.VERTEX,
    Gate.FLIP_2,
    Gate.EXCHANGE_01,
)


def apply_gate(gate: Gate, bits: Bits) -> Bits:
    """Execute one named gate in the circuit's three-bit library."""
    first, second, record = bits
    match gate:
        case Gate.VERTEX:
            # Arity.vertex exchanges the all-clear and all-set states.
            if first == second == record:
                return not first, not second, not record
            return bits
        case Gate.FLIP_0:
            return not first, second, record
        case Gate.FLIP_1:
            return first, not second, record
        case Gate.FLIP_2:
            return first, second, not record
        case Gate.EXCHANGE_01:
            first, second = exchange_ports((first, second))
            return first, second, record
        case _:
            raise ValueError(f'Unknown parity-readout gate {gate!r}.')


def parity_readout_circuit(bits: Bits) -> Bits:
    """Execute Kate's full gate word, including gates that fix their input."""
    for gate in PARITY_READOUT_PROGRAM:
        bits = apply_gate(gate, bits)
    return bits
