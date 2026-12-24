#!/usr/bin/env python3
"""Writes the one-line Wi-Fi router excuse entry to /output/entry.txt.

The router confesses it dropped the call on purpose: it is only ever
looked at when it stops working, and its lights missed the attention.
103 characters, one line, UTF-8, no link.
"""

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
