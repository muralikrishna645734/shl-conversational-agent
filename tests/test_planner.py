import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from app.agent.planner import detect_intent

tests = [
    [{"role": "user", "content": "Need assessment"}],
    [{"role": "user", "content": "Hiring Java developer"}],
    [{"role": "user", "content": "Compare OPQ and GSA"}],
    [{"role": "user", "content": "Actually add personality tests"}],
]

for test in tests:
    print(test[0]["content"])
    print("Intent:", detect_intent(test))
    print("-" * 40)