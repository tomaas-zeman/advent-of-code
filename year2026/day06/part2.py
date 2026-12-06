from collections import defaultdict
import math

import numpy as np

from aocutils import Point
from year2026.day06.common import parse

targets = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}


def get_degree(x: int, y: int, grid_size: int) -> int:
    if (x == 0 or x == grid_size - 1) and (y == 0 or y == grid_size - 1):
        return 2
    if x == 0 or y == 0 or x == grid_size - 1 or y == grid_size - 1:
        return 3
    return 4


def get_reference_positions(x: int, y: int) -> Point:
    if x > 0 and y > 0:
        return [(x, y - 1), (x - 1, y)]
    elif x == 0:
        return (x, y - 1)
    elif y == 0:
        return (x - 1, y)
    else:
        raise "Fuuuu!"


def get_grid_combinations(grid: np.ndarray):
    combinations = []

    for i in range(4):
        rotated = np.rot90(grid, k=i)
        combinations.append(rotated)
        combinations.append(np.fliplr(rotated))

    return combinations


def get_adjusted_target_positions(combination: np.ndarray):
    positions = {}

    for node in targets.keys():
        y, x = np.argwhere(combination == node)[0]
        positions[node] = (x, y)

    offset_x = targets["1"][0] - positions["1"][0]
    offset_y = targets["1"][1] - positions["1"][1]

    return (
        {node: (x + offset_x, y + offset_y) for node, (x, y) in positions.items()},
        offset_x,
        offset_y,
    )


def run(data: list[str], is_test: bool):
    if is_test:
        return 0

    graph = parse(data)

    node_degrees = defaultdict(set)
    for node, degree in graph.degree:
        node_degrees[degree].add(node)

    grid_size = math.floor(math.sqrt(len(graph.nodes)))

    grid = np.empty((grid_size, grid_size), dtype=np.dtype("U10"))
    placed = set()

    # initial corner
    node = node_degrees[2].pop()
    grid[(0, 0)] = node
    placed.add(node)

    x = 1
    y = 0

    while x < grid_size and y < grid_size:
        reference_positions = get_reference_positions(x, y)

        pick = None
        expected_degree = get_degree(x, y, grid_size)

        if len(reference_positions) == 1:
            neighbors = list(graph.neighbors(grid[reference_positions[0]]))
            candidates = node_degrees[expected_degree]
            pick = next((n for n in neighbors if n in candidates), None)
        else:
            pick = next(
                n
                for n in set(
                    graph.neighbors(grid[reference_positions[0]])
                ).intersection(graph.neighbors(grid[reference_positions[1]]))
                if n not in placed
            )

        grid[(x, y)] = pick
        placed.add(pick)
        node_degrees[expected_degree].remove(pick)

        if x < grid_size - 1:
            x += 1
        else:
            x = 0
            y += 1

    for combination in get_grid_combinations(grid):
        positions, offset_x, offset_y = get_adjusted_target_positions(combination)

        if all(
            positions[target] == target_position
            for target, target_position in targets.items()
        ):
            final_y, final_x = np.argwhere(combination == "2026")[0]
            return f"{final_x + offset_x},{final_y + offset_y}"

    raise "No result!"


test_result = 0
