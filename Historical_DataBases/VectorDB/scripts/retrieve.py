import json
import faiss
from pathlib import Path
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parents[2]

INDEX_FILE = BASE_DIR / "VectorDB" / "faiss_index" / "energy_supply.index"
METADATA_FILE = BASE_DIR / "VectorDB" / "metadata" / "metadata.json"

print("Loading embedding model...")
model = SentenceTransformer("BAAI/bge-base-en-v1.5")

print("Loading FAISS index...")
index = faiss.read_index(str(INDEX_FILE))

print("Loading metadata...")
with open(METADATA_FILE, "r", encoding="utf-8") as f:
    metadata = json.load(f)


def retrieve(query, k=5):
    """
    Perform semantic search using FAISS.
    Returns a list of retrieved nodes.
    """

    query_vector = model.encode(
        [query],
        normalize_embeddings=True
    ).astype("float32")

    scores, ids = index.search(query_vector, k)

    results = []

    for score, idx in zip(scores[0], ids[0]):

        if idx == -1:
            continue

        node = metadata[idx]

        results.append({
            "score": float(score),
            "id": node["id"],
            "name": node["name"],
            "type": node["type"],
            "path": node["path"]
        })

    return results


if __name__ == "__main__":

    query = input("Question: ")

    results = retrieve(query)

    print("\nTop Matches\n")

    for node in results:
        print(node)
