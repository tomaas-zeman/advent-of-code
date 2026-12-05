from aocutils import Point, Tuple


def hash(square_points: list[Point]):
    return ";".join([f"[{x},{y}]" for x, y in sorted(square_points)])


def get_trees_positions(data: list[str]) -> set[Point]:
    trees: set[Point] = set()

    for row_index, row in enumerate(data):
        for col_index, col in enumerate(row):
            if col == "#":
                trees.add((row_index, col_index))

    return trees


def count_squares(trees: set[Point], get_next_points: callable):
    squares = set()

    for tree in sorted(trees):
        for next_point in get_next_points(*tree, trees):
            vector = Tuple.sub(next_point, tree)
            rotated_vector = (vector[1], -vector[0])
            right_tree = Tuple.add(tree, vector)
            square_points = [
                tree,
                right_tree,
                Tuple.add(tree, rotated_vector),
                Tuple.add(right_tree, rotated_vector),
            ]

            if all(point in trees for point in square_points):
                squares.add(hash(square_points))

    return len(squares)
