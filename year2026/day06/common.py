import networkx as nx


def parse(data: list[str]) -> nx.Graph:
    graph = nx.Graph()

    for line in data:
        id, rest = line.split("-")
        for node in rest.split(","):
            graph.add_edge(id, node)

    return graph
