import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# ----------------------------------------------------
# Paths
# ----------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

INDEX_FILE = BASE_DIR / "VectorDB" / "faiss_index" / "energy_supply.index"
METADATA_FILE = BASE_DIR / "VectorDB" / "metadata" / "metadata.json"

# ----------------------------------------------------
# Load Model
# ----------------------------------------------------

print("Loading embedding model...")

model = SentenceTransformer("BAAI/bge-base-en-v1.5")

print("Model Loaded.")

# ----------------------------------------------------
# Load FAISS
# ----------------------------------------------------

print("Loading FAISS index...")

index = faiss.read_index(str(INDEX_FILE))

print(f"Vectors in index : {index.ntotal}")

# ----------------------------------------------------
# Load Metadata
# ----------------------------------------------------

with open(METADATA_FILE, "r", encoding="utf-8") as f:
    metadata = json.load(f)

print(f"Metadata loaded : {len(metadata)} records\n")

# ----------------------------------------------------
# Search Function
# ----------------------------------------------------

def search(query, top_k=5):

    query_embedding = model.encode(
        query,
        normalize_embeddings=True,
        convert_to_numpy=True
    ).astype(np.float32)

    query_embedding = np.expand_dims(query_embedding, axis=0)

    scores, indices = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        item = metadata[idx].copy()

        item["score"] = float(score)

        results.append(item)

    return results

# ----------------------------------------------------
# Main
# ----------------------------------------------------

if __name__ == "__main__":

    while True:

        query = input("\nAsk Question (type exit to quit): ")

        if query.lower() == "exit":
            break

        results = search(query)

        print("\nTop Matches\n")

        for i, item in enumerate(results, 1):

            print("-" * 50)

            print(f"Rank  : {i}")
            print(f"Score : {item['score']:.4f}")
            print(f"ID    : {item['id']}")
            print(f"Name  : {item['name']}")
            print(f"Type  : {item['type']}")
            print(f"File  : {item['path']}")