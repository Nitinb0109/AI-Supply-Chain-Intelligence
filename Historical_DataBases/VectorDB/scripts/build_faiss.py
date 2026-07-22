import faiss
import numpy as np
from pathlib import Path

# ----------------------------------------------------
# Paths
# ----------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

EMBEDDING_FILE = BASE_DIR / "VectorDB" / "embeddings" / "embeddings.npy"
INDEX_FILE = BASE_DIR / "VectorDB" / "faiss_index" / "energy_supply.index"

INDEX_FILE.parent.mkdir(parents=True, exist_ok=True)

# ----------------------------------------------------
# Load Embeddings
# ----------------------------------------------------

print("Loading embeddings...")

embeddings = np.load(EMBEDDING_FILE).astype("float32")

print(f"Loaded {embeddings.shape[0]} vectors")
print(f"Dimension : {embeddings.shape[1]}")

# ----------------------------------------------------
# Build FAISS Index
# ----------------------------------------------------

dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

index.add(embeddings)

# ----------------------------------------------------
# Save Index
# ----------------------------------------------------

faiss.write_index(index, str(INDEX_FILE))

print("\nFAISS index created successfully!")

print(f"Total vectors : {index.ntotal}")

print(f"Saved at : {INDEX_FILE}")