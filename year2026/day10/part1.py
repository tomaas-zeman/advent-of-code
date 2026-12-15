import networkx as nx
from dataclasses import dataclass
from aocutils import Point, split_list_by


@dataclass
class Map:
    graph: nx.Graph
    robots: list[Point]
    shelters: list[Point]


def parse(data: list[str]) -> list[Map]:
    maps: list[Map] = []

    for map in split_list_by(data, ""):
        graph: nx.Graph = nx.grid_2d_graph(len(map), len(map[0]))
        robots = []
        shelters = []

        for row_index, row in enumerate(map):
            for col_index, value in enumerate(row):
                if value == "@":
                    robots.append((row_index, col_index))
                elif value == "S":
                    shelters.append((row_index, col_index))
                elif value == "#":
                    graph.remove_node((row_index, col_index))

        maps.append(Map(graph, robots, shelters))

    return maps


def run(data: list[str], is_test: bool):
    maps = parse(data)

    result = 1

    for map in maps:
        lengths = []

        for i in range(len(map.robots)):
            robot = map.robots[i]
            shelter = map.shelters[i]
            lengths.append(nx.shortest_path_length(map.graph, robot, shelter))

        result *= sum(lengths)

    return result


test_result = 48384
