from year2026.day07.common import find_position


def run(data: list[str], is_test: bool):
    if is_test:
        return 0

    return find_position(data, "X")


test_result = 0
