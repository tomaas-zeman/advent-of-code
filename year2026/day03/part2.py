from aocutils import Point, Tuple
from year2026.day03.common import count_squares, get_trees_positions


def get_next_points(row: int, col: int, trees: set[Point]):
    return [
        (r, c) for r, c in trees if (r >= row and c > col) or (r > row and c >= col)
    ]


def run(data: list[str], is_test: bool):
    trees = get_trees_positions(data)
    return count_squares(trees, get_next_points)


test_result = 6
