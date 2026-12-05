"""Load the provisional JSON sample format."""

import json
from pathlib import Path

from src.schemas import Session, Turn


def load_session(path: Path) -> Session:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError("session must be a JSON object")
    session_id = raw.get("session_id")
    if not isinstance(session_id, str) or not session_id.strip():
        raise ValueError("session_id must be a nonempty string")
    turns = raw.get("turns")
    if not isinstance(turns, list) or not turns:
        raise ValueError("turns must be a nonempty array")
    parsed = []
    for index, turn in enumerate(turns):
        if not isinstance(turn, dict):
            raise ValueError(f"turn {index} must be an object")
        if turn.get("speaker") not in ("agent", "customer", "system"):
            raise ValueError(f"turn {index} has an unsupported speaker")
        text = turn.get("text")
        if not isinstance(text, str) or not text.strip():
            raise ValueError(f"turn {index} must have nonempty text")
        parsed.append(Turn(speaker=turn["speaker"], text=text))
    return Session(session_id=session_id, turns=tuple(parsed))
