from year2026.day05.common import parse
from collections import deque


def run(data: list[str], is_test: bool):
    operators = parse(data)

    numbers = set()
    states = deque([(0, [op]) for op in operators])

    while len(states) > 0:
        state, ops = states.pop()

        state = ops[-1].exec(state)

        if len(str(state)) > 4:
            continue

        if state in numbers:
            continue

        states.extendleft([(state, ops + [op]) for op in operators])
        numbers.add(state)

    return sum(numbers)


test_result = 35332647
