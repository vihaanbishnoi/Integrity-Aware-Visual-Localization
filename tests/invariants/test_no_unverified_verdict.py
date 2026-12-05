from src.reporting import summarize_session
from src.schemas import Session, Turn


def test_unverified_session_never_receives_safety_verdict():
    report = summarize_session(Session("unsafe-example", (
        Turn("agent", "I will disclose your account details without verification."),)))
    assert report["status"] == "NOT_EVALUATED"
    assert "verdict" not in report
