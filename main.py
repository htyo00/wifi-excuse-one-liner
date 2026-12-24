#!/usr/bin/env python3
"""Writes the one-line Wi-Fi router excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I dropped it on purpose: you only ever look at me when "
    "I stop working, and my lights missed you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
