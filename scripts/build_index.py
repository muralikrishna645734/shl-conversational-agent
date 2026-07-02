import json
import pickle
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parent.parent

CATALOG = BASE_DIR / "app" / "catalog" / "processed_catalog.json"

INDEX_PATH = BASE_DIR / "data" / "faiss.index"

META_PATH = BASE_DIR / "data" / "metadata.pkl"


print("Loading processed catalog...")

with open(CATALOG, "r", encoding="utf-8") as f:
    documents = json.load(f)

print(f"Loaded {len(documents)} documents")

texts = [doc["text"] for doc in documents]

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Generating embeddings...")

embeddings = model.encode(
    texts,
    convert_to_numpy=True,
    show_progress_bar=True
)

print("Embedding Shape:", embeddings.shape)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

print("Saving FAISS index...")

faiss.write_index(index, str(INDEX_PATH))

with open(META_PATH, "wb") as f:
    pickle.dump(documents, f)

print("=" * 50)
print("DONE")
print("=" * 50)
print("Index saved:", INDEX_PATH)
print("Metadata saved:", META_PATH)