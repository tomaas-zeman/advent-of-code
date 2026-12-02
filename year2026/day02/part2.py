from collections import Counter

pattern = "roygbv"


def next(instructions: Counter, index: int) -> tuple[str, int]:
    for i in range(len(pattern)):
        pick = pattern[index - i]
        if instructions[pick] > 0:
            return pick, len(pattern) - i
    raise "Bug!"


def has_instructions(intructions: Counter):
    return sum(intructions.values()) != 0


def run(data: list[str], is_test: bool):
    intructions = Counter(data[0])
    total_steps = 0
    index = 0

    while has_instructions(intructions):
        pick, steps = next(intructions, index)
        intructions[pick] -= 1
        total_steps += steps
        index = (index + steps) % len(pattern)

    return total_steps


test_result = 103
