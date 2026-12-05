def all_the_same(barcode: str, length: int, i: int) -> bool:
    chars = set(barcode[i::length])
    chars.discard("?")
    return len(chars) <= 1


def get_shortest_instruction_length(barcode: str):
    for length in range(1, len(barcode) + 1):
        match = True

        for i in range(length):
            match = match and all_the_same(barcode, length, i)

        if match:
            return length

    raise "No solution!"
