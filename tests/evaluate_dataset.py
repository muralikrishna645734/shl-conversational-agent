import requests
from pathlib import Path

API_URL = "http://127.0.0.1:8000/chat"

DATASET_FOLDER = Path("dataset")


def parse_markdown(file_path):
    """
    Parse one SHL conversation markdown file.
    """

    messages = []

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    role = None

    for line in lines:

        line = line.strip()

        if line == "**User**":
            role = "user"
            continue

        if line == "**Agent**":
            role = "assistant"
            continue

        if line.startswith(">"):
            messages.append(
                {
                    "role": role,
                    "content": line[1:].strip()
                }
            )

    return messages


def main():

    files = sorted(DATASET_FOLDER.glob("*.md"))

    print(f"\nFound {len(files)} conversation files.\n")

    for file in files:

        print("=" * 70)
        print("Conversation:", file.name)
        print("=" * 70)

        conversation = parse_markdown(file)

        response = requests.post(
            API_URL,
            json={"messages": conversation}
        )

        print("Status Code:", response.status_code)

        try:
            data = response.json()

            print("\nReply:")
            print(data.get("reply"))

            print("\nRecommendations:")

            if data["recommendations"]:
                for rec in data["recommendations"]:
                    print(f"- {rec['name']}")
            else:
                print("None")

            print("\nEnd:", data["end_of_conversation"])

        except Exception:
            print("\nRaw Response:")
            print(response.text)

        print()


if __name__ == "__main__":
    main()