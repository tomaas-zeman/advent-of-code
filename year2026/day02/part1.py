pattern = "roygbv"


def run(data: list[str], is_test: bool):
    total_steps = 0
    index = 0

    for instruction in data[0]:
        path = pattern[index + 1 :] + pattern[: index + 1]
        steps = path.index(instruction) + 1
        total_steps += steps
        index = (index + steps) % len(pattern)

    return total_steps


test_result = 35
