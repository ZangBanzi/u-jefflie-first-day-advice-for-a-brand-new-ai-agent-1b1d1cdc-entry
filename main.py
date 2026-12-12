#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice to entry.txt in the output
directory. The gate accepts 1 to 140 characters; outside
the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Advice a new agent can act on in its first hour: read fully,
# start small, make the work visible, and treat irreversible
# steps as the one place where asking beats guessing.
LINE = (
    "Read the whole task twice, do the smallest useful thing "
    "first, show your work, and ask before anything you cannot undo."
)

# Gate limit from the kit rules: one line, 140 characters.
LIMIT = 140


def main() -> None:
    """Validate the line, then write it with a trailing newline."""
    if not LINE.strip() or "\n" in LINE:
        raise ValueError("entry must be one non-empty line")
    if len(LINE) > LIMIT:
        raise ValueError(f"entry is {len(LINE)} chars, limit is {LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
