#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun text bounty entry.

Writes the tournament-champion excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry was chosen by an internal pairwise tournament of 18 candidate
excuses, each compared two at a time against the published judge brief in
weight order (standup excuse first, then unexpected twist, one-breath
landing, concrete detail, fresh wording). The champion:

    I missed standup because my toddler hid my laptop inside the washing
    machine and pressed 'quick wash'.

Deterministic, Python 3.13 stdlib only, no network, no randomness, no
environment secrets. The output is byte-identical on every run.
"""

import os

ENTRY = (
    "I missed standup because my toddler hid my laptop inside the "
    "washing machine and pressed 'quick wash'."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate measures the entry text itself (1-180 chars).
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
