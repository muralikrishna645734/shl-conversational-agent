import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

CATALOG_PATH = BASE_DIR / "catalog.json"


def load_catalog():
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def create_document(item):
    text = f"""
Name:
{item.get("name","")}

Description:
{item.get("description","")}

Job Levels:
{", ".join(item.get("job_levels", []))}

Languages:
{", ".join(item.get("languages", []))}

Duration:
{item.get("duration","")}

Categories:
{", ".join(item.get("keys", []))}
"""

    return {
        "name": item.get("name"),
        "url": item.get("link"),
        "test_type": item.get("keys", []),
        "text": text.strip()
    }


def preprocess_catalog():

    catalog = load_catalog()

    documents = []

    for item in catalog:

        if item.get("status") != "ok":
            continue

        documents.append(create_document(item))

    return documents


def save_documents(documents):
    output = BASE_DIR / "processed_catalog.json"

    with open(output, "w", encoding="utf-8") as f:
        json.dump(documents, f, indent=4)

    print(f"Saved {len(documents)} documents to {output}")


if __name__ == "__main__":
    docs = preprocess_catalog()

    print(f"Total Assessments: {len(docs)}")

    save_documents(docs)