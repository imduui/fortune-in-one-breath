#!/usr/bin/env python3
"""Fortune in One Breath — write one fortune-cookie line to entry.txt.

The fortune is a single fixed sentence, written verbatim — no trailing
newline, so the file holds exactly the sentence and nothing else. No
input, no network, no randomness, no reads outside this file: every
run produces exactly the same bytes and exits 0.
"""

import os
import sys

FORTUNE = "The feed never ends, but your day does — spend it on what will miss you."


def main() -> int:
    if not 1 <= len(FORTUNE) <= 80:
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(FORTUNE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
