from __future__ import annotations
from dataclasses import dataclass
from aocutils import Direction, Numpy


@dataclass
class Wire:
    id: str
    connectors: list[Direction]
    print_time: int

    def can_connect_with(self, wire: Wire, wire_position: Direction):
        if self.id == ".":
            return True

        if self.id == "#":
            return False

        if (
            wire_position in self.connectors
            and Direction.opposite(wire_position) in wire.connectors
        ):
            return True

        return False


WIRES = {
    w.id: w
    for w in [
        Wire("|", [Direction.UP, Direction.DOWN], 2),
        Wire("-", [Direction.RIGHT, Direction.LEFT], 3),
        Wire("L", [Direction.UP, Direction.RIGHT], 11),
        Wire("J", [Direction.UP, Direction.LEFT], 13),
        Wire("7", [Direction.DOWN, Direction.LEFT], 7),
        Wire("F", [Direction.DOWN, Direction.RIGHT], 5),
        Wire(".", [], 0),  # broken wire
        Wire("#", [], 0),  # obstacle
    ]
}


def printing_cost(row: int, col: int, wire: Wire):
    return (1 + row + 1000 * col) * wire.print_time
