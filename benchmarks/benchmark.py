"""Measure scaffold loading/reporting only; not auditor throughput."""

import json
import platform
from pathlib import Path
import statistics
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.ingestion import load_session
from src.reporting import summarize_session


def main():
    durations = []
    for _ in range(1000):
        start = perf_counter()
        summarize_session(load_session(ROOT / "data/samples/example.json"))
        durations.append((perf_counter() - start) * 1000)
    ordered = sorted(durations)
    result = {
        "scope": "scaffold JSON loading and summary only; no safety verification",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "iterations": len(durations),
        "sample_turns": 3,
        "workload": "single process; repeated bundled sample; filesystem cache may be warm",
        "latency_ms": {"median": statistics.median(durations), "p95": ordered[949],
                       "p99": ordered[989]},
    }
    target = ROOT / "benchmarks/results.json"
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
