import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from app.agent.llm import ask_llm

print(ask_llm("Say hello in one sentence."))