import json

import pytest

from src.ingestion import load_session


@pytest.mark.parametrize("raw", [None, [], {}, {"session_id": "x", "turns": []},
    {"session_id": "x", "turns": [None]},
    {"session_id": "x", "turns": [{"speaker": "unknown", "text": "hello"}]},
    {"session_id": "x", "turns": [{"speaker": "agent", "text": " "}]}])
def test_rejects_invalid_input(tmp_path, raw):
    path = tmp_path / "session.json"
    path.write_text(json.dumps(raw), encoding="utf-8")
    with pytest.raises(ValueError):
        load_session(path)


def test_preserves_multilingual_text(tmp_path):
    text = "कृपया दोबारा कॉल मत करना। من فضلك لا تتصل مجدداً."
    path = tmp_path / "session.json"
    path.write_text(json.dumps({"session_id": "multi", "turns": [
        {"speaker": "customer", "text": text}]}), encoding="utf-8")
    assert load_session(path).turns[0].text == text
