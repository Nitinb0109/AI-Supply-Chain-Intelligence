from backend.utils.node_mapper import NodeMapper

mapper = NodeMapper()

nodes = [
    "SUP-001",
    "PORT-001",
    "ROU-001"
]

print(mapper.map_nodes(nodes))