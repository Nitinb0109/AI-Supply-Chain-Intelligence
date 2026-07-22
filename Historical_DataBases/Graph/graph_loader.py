import json
from pathlib import Path

# ----------------------------------------------------
# Paths
# ----------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

GRAPH_INDEX = BASE_DIR / "graph_index.json"

# ----------------------------------------------------
# Graph Loader
# ----------------------------------------------------

class KnowledgeGraph:

    def __init__(self):

        self.config = {}

        self.edges = {}

        self.load_graph()

    # ------------------------------------------------

    def load_json(self, path):

        with open(path, "r", encoding="utf-8") as f:

            return json.load(f)

    # ------------------------------------------------

    def load_graph(self):

        print("Loading Knowledge Graph...\n")

        self.config = self.load_json(GRAPH_INDEX)

        edge_files = self.config["edges"]

        for edge_name, relative_path in edge_files.items():

            file_path = BASE_DIR / relative_path

            self.edges[edge_name] = self.load_json(file_path)

            print(f"{edge_name} : {len(self.edges[edge_name])} edges")

        print("\nKnowledge Graph Loaded Successfully!")

    # ------------------------------------------------

    def get_edge(self, edge_name):

        return self.edges.get(edge_name, [])

    # ------------------------------------------------

    def show_statistics(self):

        print("\nGraph Statistics\n")

        for edge_name, edge_list in self.edges.items():

            print(f"{edge_name:<30} {len(edge_list)}")


# ----------------------------------------------------
# Main
# ----------------------------------------------------

if __name__ == "__main__":

    graph = KnowledgeGraph()

    graph.show_statistics()