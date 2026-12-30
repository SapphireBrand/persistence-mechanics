"""Lean's completed class-blind flip on the eight minimal carriers."""

from collections.abc import Mapping
from math import sqrt
from typing import NamedTuple

from pmk_actual_root_repair import Carrier, GLUE_CLASS_CARRIERS, root_pulse


class RootPulse(NamedTuple):
    family: int
    root_index: int
    half_quarters: int


# Lean lists matrix factors left to right. On a state the rightmost acts first.
_SHORT_FACTORS = (
    RootPulse(1, 0, 2), RootPulse(1, 2, 2),
    *(RootPulse(0, index, 6) for index in range(4)),
    RootPulse(1, 1, 6), RootPulse(1, 3, 6),
    *(RootPulse(0, index, 2) for index in reversed(range(4))),
)
_FORWARD_BLOCK = tuple(RootPulse(1, index, duration) for index, duration in enumerate((1, 7, 1, 7)))
_LONG_FACTORS = (
    *_FORWARD_BLOCK,
    *(RootPulse(0, index, 6) for index in range(4)),
    *_FORWARD_BLOCK,
    *(RootPulse(0, index, 2) for index in reversed(range(4))),
)
_CLASS_RESTRICTED_FACTORS = tuple(RootPulse(1, index, duration) for index, duration in enumerate((2, 6, 2, 6)))
_BASE_ROOTS = ((1, -1, 0, 0), (1, 1, 0, 0), (0, 0, 1, -1), (0, 0, 1, 1))
_QUARTER_TURN = complex(1, -1) / sqrt(2)
_SPECTRAL_PHASES = (1, _QUARTER_TURN, -1j, -_QUARTER_TURN.conjugate(),
                    -1, -_QUARTER_TURN, 1j, _QUARTER_TURN.conjugate())


def static_flip_program(short_flip: bool, *, class_restricted: bool = False) -> tuple[RootPulse, ...]:
    """Return SplitClassBlindFlip or ClassBlindFlip.forwardPulse in execution order."""
    if class_restricted:
        return _CLASS_RESTRICTED_FACTORS[::-1]
    return (_SHORT_FACTORS if short_flip else _LONG_FACTORS)[::-1]


def class_restricted_service_word() -> tuple[RootPulse, ...]:
    """Book the commuting pulses with the two shorter pulses first."""
    return tuple(sorted(_CLASS_RESTRICTED_FACTORS[::-1], key=lambda pulse: pulse.half_quarters))


def _reflect(carrier: Carrier, root: Carrier) -> Carrier:
    # The doubled D4 coordinates are stored with 2 added to each component.
    scale = sum((coordinate - 2) * component for coordinate, component in zip(carrier, root))
    x, y, z, w = (coordinate - scale * component for coordinate, component in zip(carrier, root))
    return x, y, z, w


def _pulse_parameters(pulse: RootPulse, inverse: bool) -> tuple[Carrier, complex]:
    root = _BASE_ROOTS[pulse.root_index]
    if pulse.family == 1:
        # PairedRootFlip.axisPerm 1 exchanges the second and third axes.
        root = (root[0], root[2], root[1], root[3])
    phase = _SPECTRAL_PHASES[pulse.half_quarters]
    return root, phase.conjugate() if inverse else phase


def fixed_flip_carriers(pulse: RootPulse, *, glue_class: int) -> frozenset[Carrier]:
    """Return the basis carriers the root reflection fixes pointwise."""
    root, _ = _pulse_parameters(pulse, False)
    return frozenset(carrier for carrier in GLUE_CLASS_CARRIERS[glue_class] if _reflect(carrier, root) == carrier)


def apply_flip_pulse(
    amplitudes: Mapping[Carrier, complex], pulse: RootPulse, *, glue_class: int, inverse: bool = False,
) -> dict[Carrier, complex]:
    """Apply one timed factor of a flip word to a carrier bank."""
    root, phase = _pulse_parameters(pulse, inverse)
    return {
        carrier: root_pulse((amplitudes.get(carrier, 0), amplitudes.get(_reflect(carrier, root), 0)), phase)[0]
        for carrier in GLUE_CLASS_CARRIERS[glue_class]
    }


def apply_shared_flip_pulse(
    amplitudes: Mapping[tuple[int, Carrier], complex], pulse: RootPulse, *, glue_classes: Mapping[int, int],
    inverse: bool = False,
) -> dict[tuple[int, Carrier], complex]:
    """Apply one root pulse to tagged vector or conjugate-spinor banks."""
    if not set(glue_classes.values()) <= {1, 3}:
        raise ValueError('The shared flip requires vector or conjugate-spinor banks.')
    modes = {(address, carrier) for address, glue in glue_classes.items() for carrier in GLUE_CLASS_CARRIERS[glue]}
    if not amplitudes.keys() <= modes:
        raise ValueError('The shared flip needs valid address-tagged carriers.')
    root, phase = _pulse_parameters(pulse, inverse)
    return {
        (tag, carrier): root_pulse((amplitudes.get((tag, carrier), 0),
                                    amplitudes.get((tag, _reflect(carrier, root)), 0)), phase)[0]
        for tag, carrier in modes
    }


def shared_class_restricted_flip(
    amplitudes: Mapping[tuple[int, Carrier], complex], *, glue_classes: Mapping[int, int], inverse: bool = False,
) -> dict[tuple[int, Carrier], complex]:
    """Apply one root word to multiple vector or conjugate-spinor banks, preserving their tags."""
    state = dict(amplitudes)
    program = class_restricted_service_word()
    for pulse in reversed(program) if inverse else program:
        state = apply_shared_flip_pulse(state, pulse, glue_classes=glue_classes, inverse=inverse)
    return state


def static_flip(
    amplitudes: Mapping[Carrier, complex], *, glue_class: int, short_flip: bool, inverse: bool = False,
    class_restricted: bool = False,
) -> dict[Carrier, complex]:
    """Apply the literal root word, or its adjoint, to one carrier bank."""
    if glue_class not in GLUE_CLASS_CARRIERS:
        raise ValueError('The glue class must be 1 (vector), 2 (spinor), or 3 (conjugate spinor).')
    if class_restricted and glue_class == 2:
        raise ValueError('The class-restricted static flip requires the vector or conjugate-spinor class.')
    carriers = GLUE_CLASS_CARRIERS[glue_class]
    if not amplitudes.keys() <= carriers:
        raise ValueError(f'The static bank must use carrier labels in glue class {glue_class}.')

    program = static_flip_program(short_flip, class_restricted=class_restricted)
    if inverse:
        program = program[::-1]
    state = dict(amplitudes)
    for pulse in program:
        state = apply_flip_pulse(state, pulse, glue_class=glue_class, inverse=inverse)
    return state
