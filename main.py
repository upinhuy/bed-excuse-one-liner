#!/usr/bin/env python3
"""Write one funny line: the excuse your bed gave for not letting you get up.

The bed speaks in its own voice, in a single line of English: it held a
vote with the pillow and the blanket, gravity counted the ballots, and
Monday lost its recount.
"""

import os
import sys

LINE = "I held a vote with the pillow and the blanket at 6 a.m. \u2014 3\u20130 against your alarm, gravity counted the ballots, and Monday lost its recount."


def main() -> int:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # one line only, in English. Enforce it here so a bad line can never ship.
    text = LINE.strip()
    assert 1 <= len(text) <= 280, "line must be 1-280 characters"
    assert "\n" not in text, "line must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        out_dir = "/output"
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
