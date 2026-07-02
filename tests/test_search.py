import sys
from pathlib import Path

# Add project root to Python path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from app.retrieval.search import search

results = search("Java developer programming assessment", top_k=5)

for i, item in enumerate(results, start=1):
    print("=" * 50)
    print(i)
    print(item["name"])
    print(item["url"])