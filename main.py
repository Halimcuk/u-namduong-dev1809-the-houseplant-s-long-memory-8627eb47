#!/usr/bin/env python3
"""The Houseplant's Long Memory.

A neglected houseplant leaves one polite, quietly devastating note for the
person who forgot to water it. The plant remembers; the remembering is the
joke. The line is hardcoded: the output is identical on every run, with no
randomness, no network and no clock reads.
"""

import os

LINE = (
    "Thank you for the light; I have kept reaching for it every morning. "
    "The soil is dry an inch down now, but please do not hurry back on my account."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear previous contents one entry at a time; never remove /output itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
