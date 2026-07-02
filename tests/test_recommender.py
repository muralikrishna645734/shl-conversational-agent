import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from app.agent.recommender import recommend

context = {
    "role": "java developer",
    "experience": "4 years",
    "purpose": None,
    "technical": True,
    "personality": False,
    "leadership": False,
    "communication": True
}

results = recommend(context)

for item in results:
    print(item["name"])