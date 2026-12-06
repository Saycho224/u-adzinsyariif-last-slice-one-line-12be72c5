#!/usr/bin/env python3
"""Last Slice, One Line — entry program.

Writes the one-line entry to /output/entry.txt (the sandbox output
directory when it exists, otherwise ./output/entry.txt next to this file).

The entry is a single line, in the voice of the last slice of pizza left
in the box that nobody took. The gate: UTF-8 text of 1 to 140 characters,
not only white space.
"""

import os
import sys

ENTRY = (
    "The last slice is not food anymore \u2014 it is a test of character, "
    "and everyone at this table is failing it."
)

MAX_CHARS = 140


def output_path() -> str:
    """Sandbox output when mounted, else a local output folder."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def check_gate(text: str) -> None:
    """Fail loudly, with a diagnosable message, if the gate is missed."""
    if not text:
        raise SystemExit("gate failed: entry is empty")
    if text != text.strip():
        raise SystemExit("gate failed: entry has leading or trailing whitespace")
    if len(text) != len(text.encode("utf-8").decode("utf-8")):
        raise SystemExit("gate failed: entry is not valid UTF-8 text")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "gate failed: entry is %d characters, over the %d cap"
            % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("gate failed: entry is only white space")


def main() -> None:
    check_gate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back verification: the shipped bytes must be exactly the entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        shipped = f.read()
    if shipped != ENTRY:
        raise SystemExit(
            "verification failed: %s holds %r, expected %r"
            % (path, shipped, ENTRY)
        )
    check_gate(shipped)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
