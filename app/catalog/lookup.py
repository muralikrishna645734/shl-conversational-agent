import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CATALOG_PATH = BASE_DIR / "processed_catalog.json"

with open(CATALOG_PATH, "r", encoding="utf-8") as f:
    CATALOG = json.load(f)

def find_assessments(query: str):
    """
    Find assessments whose names appear in the user query.
    """

    query = query.lower()
    matches = []

    for item in CATALOG:

        name = item["name"].lower()

        if name in query:
            matches.append(item)

        elif "opq" in query and "opq" in name:
            matches.append(item)

        elif "gsa" in query and "global skills" in name:
            matches.append(item)

    return matches