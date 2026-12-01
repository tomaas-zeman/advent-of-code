from collections import Counter
from math import prod


def run(data: list[str], is_test: bool):
    counts = Counter(data)
    return prod([int(k) for k, _ in counts.most_common()[-3:]])


test_result = 193050
