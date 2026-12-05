"""Scaffold runner; no safety checks are implemented at this stage."""

import argparse
import json
from pathlib import Path

from src.ingestion import load_session
from src.reporting import summarize_session


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/samples/example.json"))
    parser.add_argument("--output", type=Path, default=Path("output/demo_report.json"))
    args = parser.parse_args(argv)
    try:
        report = summarize_session(load_session(args.input))
        payload = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Input/output error: {exc}\n")
    print(payload, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
