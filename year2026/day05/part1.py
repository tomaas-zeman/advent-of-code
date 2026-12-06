from year2026.day05.common import parse
from itertools import product


def run(data: list[str], is_test: bool):
    operators = parse(data)

    numbers = set()

    for key_presses in range(1, 4):
        for combination in product(operators, repeat=key_presses):
            state = 0

            for operator in combination:
                state = operator.exec(state)
                numbers.add(state)

    return sum(numbers)


test_result = 4268
