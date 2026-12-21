#!/usr/bin/env python3
"""Grandpa's funniest one-liner: a market bargain, reframed.

Writes exactly one line (at most 200 characters) to /output/entry.txt,
or to the path in ENTRY_OUTPUT when that environment variable is set
(for local testing).
"""

import os
import sys
from pathlib import Path

ENTRY_CHAR_LIMIT = 200

# The joke is built from named beats so each part earns its place:
# a proud bargain, the sting that undercuts it, grandma's verdict,
# and grandpa's stubborn reframe. Order matters: setup before payoff.
BARGAIN_BEAT = "I saved 5,000 rupiah on mangoes at Pasar Gede"
STING_BEAT = "then paid 30,000 to park"
VERDICT_BEAT = "Your grandma says I lost"
REFRAME_BEAT = "I told her the parking came with free mangoes"


def assemble_one_liner() -> str:
    """Join the four beats with the punctuation that paces the joke.

    The comma keeps the sting attached to the bargain, the full stop
    lets grandma's verdict land on its own, and the semicolon makes
    the reframe read as grandpa's immediate, unruffled reply.
    """
    setup = f"{BARGAIN_BEAT}, {STING_BEAT}."
    payoff = f"{VERDICT_BEAT}; {REFRAME_BEAT}."
    return f"{setup} {payoff}"


def check_entry_gate(line: str) -> None:
    """Fail loudly if the line would not pass the entry gate.

    The gate is deliberately strict: a non-empty single line within
    the character limit, with no stray surrounding whitespace that
    would change how the entry is read or counted.
    """
    if not line.strip():
        raise ValueError("entry line is empty")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > ENTRY_CHAR_LIMIT:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {ENTRY_CHAR_LIMIT}"
        )


def resolve_output_path() -> Path:
    """Return where the entry goes: ENTRY_OUTPUT if set, else default."""
    return Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> int:
    line = assemble_one_liner()
    check_entry_gate(line)

    output_path = resolve_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="utf-8")

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
