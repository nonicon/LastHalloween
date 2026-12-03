#!/usr/bin/env python3
"""LastHalloween — entry for "The End Is Nigh: Funniest Doomsday Prediction".

Writes a single line to <output>/entry.txt naming the day the world ends
and a short funny reason for it. The output is fully deterministic: the
same line is written on every run, so the grader's two runs agree
byte for byte.

Standard library only; no network access.
"""

import os
import sys

# The entry: a single 146-character UTF-8 line that names a precise date
# (October 31, 2028 — Halloween) plus a brief humorous explanation. Date and
# punchline form one concept: the dead return on Halloween, glance at the
# housing market, and choose to rest again, dragging Earth down with them.
ENTRY = (
    "October 31, 2028: the world ends on Halloween, when the dead rise, "
    "take one look at the housing market, and lie back down, taking Earth "
    "with them."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
