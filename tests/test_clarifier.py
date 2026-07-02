import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from app.agent.clarifier import get_clarification_question

contexts = [

    {
        "role": None,
        "experience": None
    },

    {
        "role": "java developer",
        "experience": None
    },

    {
        "role": "java developer",
        "experience": "4 years"
    }

]

for context in contexts:

    print(context)

    question = get_clarification_question(context)

    print(question)

    print("-" * 50)