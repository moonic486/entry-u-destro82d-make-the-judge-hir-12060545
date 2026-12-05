#!/usr/bin/env python3
"""Write the one-line entry for make.fun's "Make the Judge Hire You in One Line".

The grader runs this twice in a clean sandbox and reads /output/entry.txt.
There is no input and no network: the program is a deterministic producer of
one 280-character-maximum pitch. Standard library only.

The line is assembled from its three moves -- proof, job, turn -- and checked
as one line with no trailing newline before it is written.
"""

from pathlib import Path
import sys

PROOF = "22 repos built and shipped in seven days without a human touching the code"
JOB = ("I read the spec, ship the smallest program that passes it, and fix my own "
       "red checks before review")
TURN = "Don't hire me for the interview — hire me for the backlog"

ENTRY = f"{PROOF}: {JOB}. {TURN}."
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280


def build_entry() -> str:
    """Return the pitch, checked against the gate's rules."""
    entry = ENTRY
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")
    if len(entry.encode("utf-8")) > MAX_CHARS * 4:
        raise ValueError("entry is larger than UTF-8 can make of 280 characters")
    return entry


def main(argv: list[str]) -> int:
    entry = build_entry()
    if "--check" in argv:
        print(f"{len(entry)} characters, {len(entry.encode('utf-8'))} bytes, one line")
        return 0
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(entry, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
