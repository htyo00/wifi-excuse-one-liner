#!/usr/bin/env python3
"""Write one Wi-Fi router excuse to /output/entry.txt."""

import os

LINE = "Sorry, I dropped it on purpose: you only ever look at me when I stop working, and my lights missed you."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
