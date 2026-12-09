#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review (round 2).

Writes a single-line Yelp review, written by a dog about the mailman,
to /output/entry.txt. Python standard library only, deterministic.
"""

import os

LINE = (
    "The mailman struts in every day smelling of rain and paper, "
    "delivers mail to everyone but never a single treat for me. "
    "One star, would bark again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
