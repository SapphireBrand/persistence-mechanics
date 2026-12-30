"""Candidate routing code for a marked link in the aligned D4 spatial slice.

Use the eight vector-class carriers, in units where their nonzero coordinate
is +/-1. Mark the incoming link with a pair of opposite incident triangles.
Supply an initial mark. The model decodes commands and carries the mark
between links without executing a physical transport gate.
"""

from itertools import permutations, product
from typing import NamedTuple


Direction = tuple[int, int, int]
Carrier = tuple[int, int, int, int]


class SpatialSymmetry(NamedTuple):
    axes: tuple[int, int, int]
    signs: Direction

    def spatial(self, vector: Direction) -> Direction:
        x, y, z = self.axes
        sx, sy, sz = self.signs
        return sx * vector[x], sy * vector[y], sz * vector[z]

    def carrier(self, label: Carrier) -> Carrier:
        time, x, y, z = label
        return (time, *self.spatial((x, y, z)))


SYMMETRIES = tuple(
    SpatialSymmetry(axes, signs)
    for axes in permutations(range(3))
    for signs in product((-1, 1), repeat=3)
)


class MarkedLink(NamedTuple):
    sender: Direction
    triangle_pair: frozenset[Direction]

    def transformed(self, symmetry: SpatialSymmetry) -> "MarkedLink":
        return MarkedLink(
            symmetry.spatial(self.sender),
            frozenset(symmetry.spatial(vertex) for vertex in self.triangle_pair),
        )


# Vertices are relative to the receiver at the origin. The two third vertices
# are exchanged by the half-turn (x, y, z) -> (y, x, -z) about the incoming link.
BASE_LINK = MarkedLink((1, 1, 0), frozenset({(1, 0, 1), (0, 1, -1)}))
BASE_COMMANDS: dict[Carrier, Direction | None] = {
    (1, 0, 0, 0): None,  # Deliver at the receiver.
    (-1, 0, 0, 0): (-1, -1, 0),
    (0, 1, 0, 0): (1, -1, 0),
    (0, 0, 1, 0): (-1, 1, 0),
    (0, -1, 0, 0): (-1, 0, -1),
    (0, 0, -1, 0): (0, -1, 1),
    (0, 0, 0, 1): (-1, 0, 1),
    (0, 0, 0, -1): (0, -1, -1),
}


def build_tables() -> dict[MarkedLink, dict[Carrier, Direction | None]]:
    """Transport the base code, checking that equivalent frames agree."""
    tables: dict[MarkedLink, dict[Carrier, Direction | None]] = {}
    for symmetry in SYMMETRIES:
        link = BASE_LINK.transformed(symmetry)
        commands = {
            symmetry.carrier(label): None if exit is None else symmetry.spatial(exit)
            for label, exit in BASE_COMMANDS.items()
        }
        if tables.setdefault(link, commands) != commands:
            raise ValueError("Two frames give different commands for one marked link")
    return tables


TABLES = build_tables()


def decode(link: MarkedLink, label: Carrier) -> Direction | None:
    """Return the outgoing displacement, or None for local delivery."""
    return TABLES[link][label]


def carry_mark(link: MarkedLink, direction: Direction) -> MarkedLink:
    """Express the carried mark at the receiver one forwarding hop later."""
    if direction not in TABLES[link].values():
        raise ValueError("Direction is not a shortest-path forwarding exit")

    # The old travel direction is -link.sender. The bisector reflection
    # exchanges it with direction, so it sends link.sender to -direction.
    sx, sy, sz = link.sender
    dx, dy, dz = direction
    nx, ny, nz = sx + dx, sy + dy, sz + dz
    norm_squared = nx * nx + ny * ny + nz * nz
    if norm_squared == 0:
        return link

    def reflect(vertex: Direction) -> Direction:
        x, y, z = vertex
        # For the admitted turns the normal is a root or twice a coordinate
        # axis. The reflection is therefore integral on the spatial lattice.
        scale = 2 * (x * nx + y * ny + z * nz) // norm_squared
        return x - scale * nx, y - scale * ny, z - scale * nz

    return MarkedLink(
        (-dx, -dy, -dz),
        frozenset(reflect(vertex) for vertex in link.triangle_pair),
    )


if __name__ == "__main__":
    for link, commands in TABLES.items():
        if link.sender != BASE_LINK.sender:
            continue
        print(f"Incoming from {link.sender}, triangle pair {sorted(link.triangle_pair)}")
        for label, direction in sorted(commands.items()):
            if direction is None:
                print(f"  {label} -> deliver here")
            else:
                next_link = carry_mark(link, direction)
                print(f"  {label} -> {direction}, next pair {sorted(next_link.triangle_pair)}")
