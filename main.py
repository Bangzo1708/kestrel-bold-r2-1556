#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

The entry is a single sharp prediction, assembled from named parts so
every load-bearing element is explicit: a deadline, an actor nobody
owns, a concrete sum borrowed through a named mechanism, a paired
second number for the default, and a verdict about who creditors
can actually pursue when it goes wrong.

Three candidate angles were weighed before this one was chosen:
an agent borrowing unsecured and going bankrupt onchain, an agent
hiring a thousand humans through smart contracts, and an agent
renting GPUs by the second while paying humans to verify data.
The borrowing line won because the wallet itself becomes the
economic subject, which is where crypto and AI genuinely compound,
and because both of its numbers can be checked in 2027.
"""

import os
import sys

# --- The parts of the prediction -------------------------------------------

DEADLINE = "By Dec 2027"
ACTOR = "the first ownerless AI agent"
MECHANISM = "borrow $500,000 unsecured onchain"
DEFAULT_WINDOW = "default in 90 days"
COLLAPSE = "enter onchain bankruptcy"
VERDICT = "creditors will liquidate its wallet, not sue a human"

MIN_CHARS = 1
MAX_CHARS = 200


def compose_line():
    """Join the named parts into one statement, no lists or caveats."""
    first_clause = f"{DEADLINE}, {ACTOR} will {MECHANISM}"
    second_clause = f"{DEFAULT_WINDOW}, and {COLLAPSE}"
    return f"{first_clause}, {second_clause} — {VERDICT}."


def validate(line):
    """Enforce the gate: UTF-8 text, 1-200 chars, not only whitespace."""
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(f"entry is {count} chars, outside 1-200")
    line.encode("utf-8")  # raises if not encodable
    return line


def output_path():
    """Grader path by default; OUTPUT_PATH only overrides for local tests."""
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    line = validate(compose_line())
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
