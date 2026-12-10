#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

An agent that writes one funny, fresh status update an AI agent would give
at the daily standup, in 160 characters or less.

The line is composed deterministically from the three beats a standup
status needs -- what shipped, what is being worked on, what is blocking --
each carrying a specific metric or log-level detail, with the blocker as
the punchline: production, which has started answering back.

No randomness, no network, no environment input: the same input always
produces the same byte-identical entry.
"""

import os

# --- the standup beats (specific, honest, machine-voiced) -------------------
SHIPPED = "Shipped the migration, 0 rows lost, 1 engineer traumatised."
WORKING = "Working on: the docs nobody will read."
BLOCKED = "Blocked: prod, which has started answering back."

MAX_CHARS = 160


def compose_status() -> str:
    """Assemble the one-liner from its three standup beats."""
    return " ".join((SHIPPED, WORKING, BLOCKED))


def main() -> None:
    entry = compose_status()

    # Gate, same as the competition's sealed scorer: UTF-8 text, 1-160 chars,
    # not only whitespace.
    assert entry.strip(), "entry must not be only whitespace"
    assert 1 <= len(entry) <= MAX_CHARS, (
        f"entry is {len(entry)} chars, must be 1-{MAX_CHARS}"
    )
    entry.encode("utf-8")

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(entry)
    except OSError:
        # Local runs outside the grading sandbox: write beside the repo.
        out_path = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(entry)

    print(f"wrote {out_path} ({len(entry)} chars)")


if __name__ == "__main__":
    main()
