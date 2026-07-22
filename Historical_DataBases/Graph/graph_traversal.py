import json
from pathlib import Path
from collections import defaultdict

BASE_DIR = Path(__file__).resolve().parent
GRAPH_INDEX = BASE_DIR / "graph_index.json"


def get_source_target(edge):
    """
    Extract source and target from different edge formats.
    """

    # Source node
    source = (
        edge.get("source")
        or edge.get("source_id")
        or edge.get("incident_id")
    )

    # Target node
    target = (
        edge.get("target")
        or edge.get("target_id")
        or edge.get("entity_id")
    )

    return source, target


class GraphTraversal:

    def __init__(self):

        print("Loading Graph...")

        self.edges = defaultdict(list)

        # Load graph index
        with open(GRAPH_INDEX, "r", encoding="utf-8") as f:
            graph_index = json.load(f)

        # Load all edge files
        for edge_name, edge_file in graph_index["edges"].items():

            edge_path = BASE_DIR / edge_file

            print(f"\nLoading: {edge_name}")
            print(f"File: {edge_path}")

            with open(edge_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            if not isinstance(data, list):
                raise ValueError(
                    f"{edge_name} should contain a JSON list."
                )

            for i, edge in enumerate(data):

                source, target = get_source_target(edge)

                if source is None or target is None:

                    print("\n========================================")
                    print("INVALID EDGE FOUND")
                    print(f"File : {edge_name}")
                    print(f"Index: {i}")
                    print(edge)
                    print("========================================\n")

                    raise KeyError(
                        f"Unknown edge format in {edge_name}"
                    )

                self.edges[source].append(target)

        print("\nGraph Loaded Successfully!\n")

    def bfs(self, start_node, max_depth=3):

        visited = set()
        queue = [(start_node, 0)]
        result = []

        while queue:

            node, depth = queue.pop(0)

            if node in visited:
                continue

            visited.add(node)
            result.append(node)

            if depth >= max_depth:
                continue

            for neighbour in self.edges.get(node, []):

                if neighbour not in visited:
                    queue.append((neighbour, depth + 1))

        return result

    def neighbours(self, node):
        return self.edges.get(node, [])

    def expand_retrieved_nodes(self, retrieved_nodes, max_depth=3):

        expanded_nodes = set()

        for node in retrieved_nodes:

            node_id = node["id"]

            related = self.bfs(node_id, max_depth)

            expanded_nodes.update(related)

        return list(expanded_nodes)


if __name__ == "__main__":

    graph = GraphTraversal()

    print(graph.neighbours("SUP-001"))
    print()
    print(graph.bfs("SUP-001"))