from aocutils import Direction, Numpy
from year2026.day09.common import WIRES, printing_cost


def find_connections(directions: list[Direction]) -> list[str]:
    connections = []

    for key, wire in WIRES.items():
        if len(set(wire.connectors).intersection(set(directions))) == 2:
            connections.append(key)

    return connections


def find_options_for_broken_spot(board, row, col) -> list[str]:
    can_connect_from_unknown = []
    can_connect_from_wire = []

    for neighbor_position in Numpy.valid_neighbor_positions_of((row, col), board):
        direction = Direction.infer_direction((row, col), neighbor_position)
        neighbor = board[neighbor_position]

        if neighbor == ".":
            can_connect_from_unknown.append(direction)

        if Direction.opposite(direction) in WIRES[neighbor].connectors:
            can_connect_from_wire.append(direction)

    # prioritize connection with existing wires
    options: list[str] = find_connections(can_connect_from_wire)

    # fallback to connection with unknown slots
    if len(options) == 0:
        options = find_connections(can_connect_from_wire + can_connect_from_unknown)

    return options


def run(data: list[str], is_test: bool):
    board = Numpy.from_input_as_str(data)

    while True:
        board_updated = False

        for value, row, col in Numpy.all_items(board):
            if value != ".":
                continue

            options = find_options_for_broken_spot(board, row, col)
            if len(options) == 1:
                board[(row, col)] = options[0]
                board_updated = True

        if not board_updated:
            break

    return sum(
        printing_cost(row, col, WIRES[item])
        for item, row, col in Numpy.all_items(board)
    )


test_result = 290521
