import json
import os
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")

def load_json(relative: str):
    return json.loads((DATA / relative).read_text(encoding="utf-8"))
