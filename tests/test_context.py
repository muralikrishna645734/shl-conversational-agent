import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from app.agent.context import extract_context

messages = [
    {
        "role": "user",
        "content": "Hiring Java developer"
    },
    {
        "role": "assistant",
        "content": "How much experience?"
    },
    {
        "role": "user",
        "content": "Around 4 years"
    },
    {
        "role": "assistant",
        "content": "Technical only?"
    },
    {
        "role": "user",
        "content": "Need communication also."
    }
]

context = extract_context(messages)

print(context)