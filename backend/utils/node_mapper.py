import json
from pathlib import Path


class NodeMapper:
    """
    Maps graph node IDs to human-readable information
    using metadata.json.
    """

    def __init__(self):

        base_dir = Path(__file__).resolve().parents[2]

        metadata_path = (
            base_dir
            / "Historical_DataBases"
            / "VectorDB"
            / "metadata"
            / "metadata.json"
        )

        with open(metadata_path, "r", encoding="utf-8") as f:
            metadata = json.load(f)

        # Dictionary for O(1) lookup
        self.lookup = {
            item["id"]: item
            for item in metadata
        }

    # -------------------------------------------------

    def get_node(self, node_id):
        """
        Returns complete node information.
        """

        return self.lookup.get(node_id)

    # -------------------------------------------------

    def get_name(self, node_id):
        """
        Returns only node name.
        """

        node = self.lookup.get(node_id)

        if node:
            return node["name"]

        return node_id

    # -------------------------------------------------

    def map_nodes(self, node_ids):
        """
        Convert list of IDs into metadata.
        """

        results = []

        for node_id in node_ids:

            node = self.lookup.get(node_id)

            if node:

                results.append({
                    "id": node["id"],
                    "name": node["name"],
                    "type": node["type"],
                    "path": node["path"]
                })

            else:

                results.append({
                    "id": node_id,
                    "name": node_id,
                    "type": "Unknown",
                    "path": ""
                })

        return results