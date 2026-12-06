import networkx as nx

from year2026.day06.common import parse


def run(data: list[str], is_test: bool):
    return int(nx.center(parse(data))[0])


test_result = 6
