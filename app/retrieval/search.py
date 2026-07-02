import pickle
from pathlib import Path

import faiss
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parent.parent.parent

INDEX_PATH = BASE_DIR / "data" / "faiss.index"

META_PATH = BASE_DIR / "data" / "metadata.pkl"

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index(str(INDEX_PATH))

with open(META_PATH, "rb") as f:
    metadata = pickle.load(f)


def search(query, top_k=5):
    query_embedding = model.encode([query])

    distances, indices = index.search(query_embedding, top_k)

    results = []

    for idx in indices[0]:
        results.append(metadata[idx])

    return results