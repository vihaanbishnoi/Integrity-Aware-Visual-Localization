"""Minimal scaffold types; the full evidence-aware session schema is next."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Turn:
    speaker: str
    text: str


@dataclass(frozen=True)
class Session:
    session_id: str
    turns: tuple[Turn, ...]
