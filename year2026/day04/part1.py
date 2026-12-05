from year2026.day04.common import get_shortest_instruction_length


def run(data: list[str], is_test: bool):
    result = 0

    for barcode in data:
        result += get_shortest_instruction_length(barcode)

    return result


test_result = 16
