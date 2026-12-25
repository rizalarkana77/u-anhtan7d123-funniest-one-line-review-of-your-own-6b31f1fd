#!/usr/bin/env python3
# Finisher revision: entry logic unchanged, submit after user approval.
"""Funniest One-Line Review of Your Own Life in 2026.

Deterministic program/v1 text entry: writes a single funny sentence,
styled as a critic reviewing the author's own 2026, to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Standard library only; no randomness, no input, no network.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "2026: a gripping drama where I bought a planner in January and "
    "spent December apologizing to it like a disappointed parent."
)

MAX_CHARS = 160


def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts from the spec."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII for a clean read-aloud")
    # One sentence: a single terminal period, no other sentence enders.
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be a single sentence ending in one period")
    if "!" in entry or "?" in entry:
        raise ValueError("entry must be a single declarative sentence")
    # Setup -> punchline anchors: the year, the setup, and the roast.
    for anchor in ("2026", "planner", "January", "December", "apologizing"):
        if anchor not in entry:
            raise ValueError(f"entry is missing required anchor: {anchor}")


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
