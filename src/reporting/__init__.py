"""Explicitly distinguish loaded input from a completed audit."""

from src.schemas import Session


def summarize_session(session: Session) -> dict:
    return {
        "session_id": session.session_id,
        "turn_count": len(session.turns),
        "status": "NOT_EVALUATED",
        "reason": "Repository scaffold only; verification modules are not implemented.",
    }
