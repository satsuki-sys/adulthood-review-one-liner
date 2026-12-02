#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun bounty entry.

Writes a single-line product review of being an adult to /output/entry.txt.
Self-contained: no network, no secrets, no files outside this repo.
"""

import os

ENTRY = (
    "One star. Adulthood's Sunday nights are the loading screen "
    "for a week I already paid for and can't refund."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
