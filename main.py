#!/usr/bin/env python3
"""Release Notes From Real Life — round 2 entry.

Writes one brutally honest changelog line to /output/entry.txt.

Deterministic: no network, no clock, no randomness, no environment input.
The text is a fixed constant, so every run produces byte-identical output.
Python standard library only.
"""

import os

ENTRY = (
    "Fixed: snooze pressed 14 times is now logged as one successful "
    "wake-up. Alarm declared victory at 09:47. User was not consulted. "
    "(BUG-0147)"
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate check, same rule the scorer applies: 1 to 160 characters,
    # not only white space. Fail loudly here rather than ship an
    # invalid entry.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
