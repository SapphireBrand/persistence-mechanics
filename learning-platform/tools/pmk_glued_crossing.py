"""GluedRegister crossings in doubled lattice coordinates."""

from collections.abc import Mapping

from pmk_actual_root_repair import Carrier, transport_reference_seed


Point = tuple[int, ...]  # concatenated pair of doubled D4 coordinates
COMPACT_SWAP_LAYERS = 2
_CROSSING_WORD = ((0, 6, 7), (0, 6, 6), (2, 6, 6), (2, 2, 5), (2, 4, 3), (2, 0, 7))
_TRIALITY = ((1, 1, 1, -1), (1, 1, -1, 1), (1, -1, 1, 1), (1, -1, -1, -1))


def carrier_vector(glue_index: int, index: int) -> Carrier:
    """Return GluedRegister.carrier in Lean's native carrier order."""
    if glue_index == 0:
        x, y, z, w = (2 * (-1)**(index % 2) if axis == index // 2 else 0 for axis in range(4))
        return x, y, z, w
    x, y, z = ((-1)**((index >> axis) & 1) for axis in range(3))
    return x, y, z, (-1)**(glue_index - 1) * x * y * z


def carrier_frame(glue_index: int, index: int) -> Carrier:
    """Transport a signed vector-frame index to the requested glue class."""
    vector = carrier_vector(0, index)
    for _ in range(glue_index):
        x, y, z, w = (sum(a * b for a, b in zip(row, vector)) // 2 for row in _TRIALITY)
        vector = x, y, z, w
    return vector


def crossing_roots(*, reverse: bool = False) -> tuple[Point, ...]:
    word = _CROSSING_WORD[::-1] if reverse else _CROSSING_WORD
    return tuple(carrier_vector(glue, first) + carrier_vector(glue, second) for glue, first, second in word)


def reflect_pair(point: Point, root: Point) -> Point:
    coefficient = sum(x * y for x, y in zip(point, root)) // 4
    return tuple(x - coefficient * y for x, y in zip(point, root))


def cross_glued_pair(point: Point, *, reverse: bool = False) -> Point:
    """Apply the forward root word, or the reversed word for the inverse."""
    for root in crossing_roots(reverse=reverse):
        point = reflect_pair(point, root)
    return point


def fused_address_zero_word(channel_index: int, *, matched: bool) -> tuple[Point, ...]:
    """Compiled half-pulses for the generation-one static input at address zero."""
    if not matched:
        # In the bypass, compose the gapped crossing with the inverse glued crossing.
        return ((1, 1, -1, 1, 1, -1, -1, -1), (1, 1, -1, 1, -1, 1, 1, 1),
                (0, 2, 0, 0, 0, 0, 0, -2), (0, 2, 0, 0, 0, 0, 0, 2))
    # The encoded reference and glued exchanges cancel on a match. The
    # remainder is the gapped crossing specialized to a fixed channel.
    sign = 2 if channel_index // 2 % 2 else -2
    return ((0, 0, 0, 2, 0, 0, 0, 2), (0, 0, 2, 0, 0, 0, -2, 0),
            (0, 2, 0, 0, 0, 2, 0, 0), (2, 0, 0, 0, -2, 0, 0, 0), (0, 2, 0, sign, 0, 0, 0, 0))


def _swap_root(axis: int) -> Point:
    root = carrier_vector(0, 2 * axis)
    return root + tuple(-x for x in root)


def parallel_swap_roots(*, reverse: bool = False) -> tuple[tuple[Point, Point], ...]:
    """Group Lean's four mutually orthogonal swap roots into two fixed pairs."""
    pairs = ((_swap_root(0), _swap_root(1)), (_swap_root(2), _swap_root(3)))
    return pairs[::-1] if reverse else pairs


def _serial_swap_roots(reverse: bool) -> tuple[Point, ...]:
    roots = tuple(root for pair in parallel_swap_roots() for root in pair)
    return roots[::-1] if reverse else roots


def _parallel_reflection_pair(point: Point, roots: tuple[Point, Point]) -> Point:
    first, second = roots
    a = sum(x * r for x, r in zip(point, first)) // 4
    b = sum(x * r for x, r in zip(point, second)) // 4
    # Orthogonality leaves each coefficient unchanged by the other pulse.
    return tuple(x - a * r - b * s for x, r, s in zip(point, first, second))


def _validate_swap_state(amplitudes: Mapping[Point, complex], glue_index: int) -> None:
    carriers = {carrier_vector(glue_index, i) for i in range(8)}
    if any(point[:4] not in carriers or point[4:] not in carriers for point in amplitudes):
        raise ValueError('The crossing needs pairs of minimal carriers in the supplied glue class.')


def parallel_swap_state(
    amplitudes: Mapping[Point, complex], *, glue_index: int, reverse: bool = False,
) -> dict[Point, complex]:
    """Apply the two fixed pairs, assuming simultaneous half-pulses within each pair."""
    _validate_swap_state(amplitudes, glue_index)
    state = dict(amplitudes)
    for roots in parallel_swap_roots(reverse=reverse):
        state = transport_reference_seed(state, lambda point: _parallel_reflection_pair(point, roots))
    return state


def serial_swap_state(
    amplitudes: Mapping[Point, complex], *, glue_index: int, reverse: bool = False,
) -> dict[Point, complex]:
    """Use Lean's four fixed swap roots, one complete half-pulse at a time."""
    _validate_swap_state(amplitudes, glue_index)
    state = dict(amplitudes)
    for root in _serial_swap_roots(reverse):
        state = transport_reference_seed(state, lambda point: reflect_pair(point, root))
    return state


def shared_serial_swap_state(
    amplitudes: Mapping[tuple[int, Point], complex], *, reverse: bool = False,
) -> dict[tuple[int, Point], complex]:
    """Apply each fixed swap pulse once to an address-tagged direct sum of root states."""
    state = dict(amplitudes)
    for root in _serial_swap_roots(reverse):
        state = transport_reference_seed(state, lambda mode: (mode[0], reflect_pair(mode[1], root)))
    return state


def _compact_swap_layer(point: Point, layer: int) -> tuple[Point, bool]:
    first, second = point[:4], point[4:]
    if all(a == -b for a, b in zip(first, second)):
        # The antipodal input itself is a glued root of squared length 8.
        return (reflect_pair(point, point), True) if layer == 0 else (point, False)
    moving_axes = tuple(axis for axis in range(4) if first[axis] != second[axis])
    if layer >= len(moving_axes):
        return point, False
    return reflect_pair(point, _swap_root(moving_axes[layer])), True


def compact_swap(first: Carrier, second: Carrier, *, reverse: bool = False) -> tuple[Point, int]:
    """Swap a same-class minimal-carrier basis pair and count its nonidentity pulses."""
    point = first + second
    layers = range(COMPACT_SWAP_LAYERS)
    count = 0
    for layer in reversed(layers) if reverse else layers:
        point, applied = _compact_swap_layer(point, layer)
        count += applied
    return point, count


def compact_swap_state(
    amplitudes: Mapping[Point, complex], *, glue_index: int, reverse: bool = False,
) -> dict[Point, complex]:
    """Apply two controlled reflection layers linearly, with no label readout."""
    _validate_swap_state(amplitudes, glue_index)
    layers = range(COMPACT_SWAP_LAYERS)
    state = dict(amplitudes)
    for layer in reversed(layers) if reverse else layers:
        # Coordinate swaps preserve both the difference mask and coordinate
        # sums. Negating an antipodal pair preserves its root up to sign.
        # Each selected reflection therefore has the same control on its
        # output, so the layer is a permutation even on intermediate states.
        state = transport_reference_seed(state, lambda point: _compact_swap_layer(point, layer)[0])
    return state
