#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt (override with OUTPUT_PATH).

The line: the driver missed the exit, and the GPS cheerfully confesses it
missed the exit too, then reframes the shared failure as teamwork.
No "recalculating" — the judge's brief explicitly discounts that gag.
"""

import os
import sys

LINE = (
    "You have missed your exit. That is fine. "
    "I have also missed your exit. We are in this together now."
)

MIN_CHARS = 1
MAX_CHARS = 200
# The judge's brief discounts the worn-out recalculating gag; never use it.
BANNED = ("recalculat",)


def validate(line: str) -> None:
    """Gate: 1-200 chars, exactly one line, non-blank, fresh angle."""
    if not line.strip():
        raise ValueError("entry is blank")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"entry is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    lowered = line.lower()
    if "together" not in lowered:
        raise ValueError("entry must keep the solidarity punch ('together')")
    for word in BANNED:
        if word in lowered:
            raise ValueError(f"entry uses the banned worn-out gag: {word!r}")
    if not line.startswith("You have missed your exit."):
        raise ValueError("entry must open on the missed exit")


def main() -> int:
    validate(LINE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"OK: wrote {len(LINE)}-character entry to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
