#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse.

Writes a single-sentence excuse for being late to /output/entry.txt.
Gate: UTF-8 text, 1-160 characters, not only whitespace.
"""

import os

LINE = "My cat stepped on my keyboard and emailed my boss my resignation, so I spent the morning un-resigning myself."


def main():
    # One line, one sentence, one funny beat: the cat, the keyboard, the
    # accidental resignation email, and a whole morning spent undoing it.
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
