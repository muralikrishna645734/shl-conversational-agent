import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.agent.comparison import compare_assessments

reply, docs = compare_assessments(
    "Compare OPQ32r and Global Skills Assessment"
)

print(reply)

print("\nRetrieved:\n")

for d in docs:
    print(d["name"])