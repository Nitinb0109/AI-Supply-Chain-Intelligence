import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer

# ----------------------------------------------------
# Paths
# ----------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

NODES_DIR = BASE_DIR / "Nodes"

EMBEDDING_DIR = BASE_DIR / "VectorDB" / "embeddings"
METADATA_DIR = BASE_DIR / "VectorDB" / "metadata"

EMBEDDING_DIR.mkdir(parents=True, exist_ok=True)
METADATA_DIR.mkdir(parents=True, exist_ok=True)

EMBEDDING_FILE = EMBEDDING_DIR / "embeddings.npy"
METADATA_FILE = METADATA_DIR / "metadata.json"

# ----------------------------------------------------
# Load Embedding Model
# ----------------------------------------------------

print("Loading embedding model...")

model = SentenceTransformer("BAAI/bge-base-en-v1.5")

print("Model loaded successfully.\n")

# ----------------------------------------------------
# Helper Functions
# ----------------------------------------------------

def get_first(data, keys):
    """
    Returns the first available key from a dictionary.
    """
    for key in keys:
        value = data.get(key)
        if value not in (None, ""):
            return value
    return ""


def create_embedding_text(data: dict, node_type: str) -> str:
    """
    Convert JSON node into readable text for embedding.
    """

    text_parts = [node_type]

    for key, value in data.items():

        if value is None:
            continue

        if isinstance(value, list):

            if not value:
                continue

            value = ", ".join(map(str, value))

        elif isinstance(value, dict):

            value = json.dumps(value)

        text_parts.append(f"{key}: {value}")

    return ". ".join(text_parts)

# ----------------------------------------------------
# Load All Nodes
# ----------------------------------------------------

def load_all_nodes():

    documents = []
    metadata = []

    index = 0

    print("Scanning node folders...\n")

    for folder in sorted(NODES_DIR.iterdir()):

        if not folder.is_dir():
            continue

        node_type = folder.name

        json_files = sorted(folder.glob("*.json"))

        print(f"{node_type:<20} {len(json_files)} files")

        for file in json_files:

            with open(file, "r", encoding="utf-8") as f:
                data = json.load(f)

            text = create_embedding_text(data, node_type)

            documents.append(text)

            # ----------------------------------------
            # Extract ID
            # ----------------------------------------

            node_id = get_first(data, [
                "id",
                "country_id",
                "route_id",
                "port_id",
                "refinery_id",
                "commodity_id",
                "incident_id"
            ])

            # ----------------------------------------
            # Extract Name
            # ----------------------------------------

            node_name = get_first(data, [
                "name",
                "country_name",
                "route_name",
                "port_name",
                "refinery_name",
                "commodity_name",
                "incident_name"
            ])

            metadata.append({

                "index": index,

                "id": node_id,

                "type": node_type,

                "name": node_name,

                "path": str(file.relative_to(BASE_DIR))

            })

            index += 1

    print()

    return documents, metadata

# ----------------------------------------------------
# Generate Embeddings
# ----------------------------------------------------

def generate_embeddings(documents):

    print("Generating embeddings...\n")

    embeddings = model.encode(

        documents,

        show_progress_bar=True,

        convert_to_numpy=True,

        normalize_embeddings=True

    )

    return embeddings

# ----------------------------------------------------
# Save Outputs
# ----------------------------------------------------

def save_outputs(embeddings, metadata):

    np.save(EMBEDDING_FILE, embeddings)

    with open(METADATA_FILE, "w", encoding="utf-8") as f:

        json.dump(metadata, f, indent=4)

    print("\nSaved Successfully!")

    print(f"Embeddings : {EMBEDDING_FILE}")

    print(f"Metadata   : {METADATA_FILE}")

# ----------------------------------------------------
# Main
# ----------------------------------------------------

def main():

    documents, metadata = load_all_nodes()

    print(f"Total Nodes : {len(documents)}")

    embeddings = generate_embeddings(documents)

    print(f"\nEmbedding Shape : {embeddings.shape}")

    save_outputs(embeddings, metadata)

# ----------------------------------------------------

if __name__ == "__main__":
    main()