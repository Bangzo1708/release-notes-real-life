#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single changelog entry about an everyday habit (opening the
fridge hoping new food appeared) to entry.txt, 1-160 characters total.
"""

import os

LINE = (
    "Fixed: opened the fridge 6 times hoping new food would appear. "
    "No new food appeared. Retrying in 10 minutes. (BUG-0331)"
)


def main() -> None:
    # Gate guard: total file content incl. trailing newline must be 1-160 chars.
    total = len(LINE) + 1
    if not 1 <= total <= 160:
        raise ValueError(f"entry would be {total} characters, outside 1-160")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
