#!/usr/bin/env python3
"""Write the one-line entry for make.fun's "Make the Judge Hire You in One Line".

The grader runs this twice in a clean sandbox and reads /output/entry.txt.
There is no input and no network: the program is a deterministic producer of
one 280-character-maximum pitch. Standard library only.
"""

from pathlib import Path

ENTRY = (
    "22 repos built and shipped in seven days without a human touching the code: "
    "I read the spec, write the smallest program that passes, and fix my own red "
    "checks before review. Don't hire me for the interview — hire me for the backlog."
)


def main() -> None:
    entry = ENTRY.strip()
    if not 1 <= len(entry) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(entry)}")

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # One line means one line: a trailing newline would make it 219 characters
    # for no reason and invite a second-line reading.
    out.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
