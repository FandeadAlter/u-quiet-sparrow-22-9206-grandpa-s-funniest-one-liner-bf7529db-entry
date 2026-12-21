#!/usr/bin/env python3
"""Grandpa's funniest one-liner: a market bargain, reframed.

Writes exactly one line (at most 200 characters) to /output/entry.txt,
or to the path in ENTRY_OUTPUT when that environment variable is set
(for local testing).
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 200

# The joke is built from named beats so each part earns its place:
# a proud bargain, the sting that undercuts it, grandma's verdict,
# and grandpa's stubborn reframe.
BEATS = {
    "bargain": "I saved 5,000 rupiah on mangoes at Pasar Gede",
    "sting": "then paid 30,000 to park",
    "verdict": "Your grandma says I lost",
    "reframe": "I told her the parking came with free mangoes",
}


def build_line() -> str:
    """Assemble the one-liner from its beats."""
    return (
        f"{BEATS['bargain']}, {BEATS['sting']}. "
        f"{BEATS['verdict']}; {BEATS['reframe']}."
    )


def validate(line: str) -> None:
    """Fail loudly if the line would not pass the entry gate."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )


def main() -> int:
    line = build_line()
    validate(line)

    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="utf-8")

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
