#!/usr/bin/env python3
"""One sentence that makes a stranger smile - make.fun entry.

A program that writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
One concrete scene: a stranger in a lift carrying seventeen mangoes
thanks you for holding the door by offering you the one mango that
is already half-eaten - by him. Warm, absurd, and the twist lands
on the very last word.
"""

import os
import sys

LINE = "You held the lift door for a man carrying seventeen mangoes, and he thanked you by offering you the one that was already half-eaten \u2014 by him."

MAX_CHARS = 280
ONE_SENTENCE = True  # the gate requires exactly one sentence


def main():
    if len(LINE) > MAX_CHARS:
        raise ValueError("line exceeds 280 characters")
    if not ONE_SENTENCE or LINE.count(".") > 1:
        raise ValueError("entry must be a single sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
