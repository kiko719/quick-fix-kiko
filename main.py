#!/usr/bin/env python3
"""Quick Fix, Three Days Later - make.fun one-line status entry.

Writes exactly one status line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only.
"""

import os
import sys
from pathlib import Path

# The whole entry: one cheerful status line from an agent whose
# five-minute patch quietly became a three-day rewrite. The joke
# escalates in three beats - patch declared complete, then login
# and billing replaced, then the concept of Tuesday itself - and
# lands on the original bug getting a memorial page plus a smaller
# bug named after it, as if that were a tidy outcome.
STATUS = (
    "Status: the five-minute patch is complete. Day 3: I have replaced "
    "the login, billing, and the concept of Tuesday; the original bug "
    "now has its own memorial page and a smaller bug named after it."
)

LIMIT = 280


def validate(text):
    """Return a list of problems with the candidate entry text."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) > LIMIT:
        problems.append(f"entry is {len(text)} chars, over the {LIMIT} limit")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if not text.isascii():
        problems.append("entry must be plain ASCII")
    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")
    # The gate counts characters, but keep the encoded size sane too:
    # for pure ASCII the two numbers must agree exactly.
    if len(text.encode("utf-8")) != len(text):
        problems.append("entry byte length differs from character length")
    return problems


def main():
    problems = validate(STATUS)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(STATUS, encoding="utf-8")

    written = target.read_text(encoding="utf-8")
    if written != STATUS:
        print("read-back mismatch after writing entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {len(written)}/{LIMIT} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
