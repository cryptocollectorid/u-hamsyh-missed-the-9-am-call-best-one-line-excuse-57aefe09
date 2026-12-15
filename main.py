#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes a single one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only, deterministic.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry — I was awake at 8:58, then blinked with ambition "
    "and opened my eyes at 9:47 in yesterday's shirt."
)

MIN_CHARS = 1
MAX_CHARS = 120


def validate_entry(entry: str) -> str | None:
    """Return an error message if *entry* breaks the gate, else None."""
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        return (
            f"entry length {len(entry)} outside gate "
            f"{MIN_CHARS}-{MAX_CHARS} chars"
        )
    if "\n" in entry or "\r" in entry:
        return "entry must be a single line"
    if entry != entry.strip():
        return "entry must not have leading or trailing whitespace"
    return None


def main() -> int:
    error = validate_entry(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
