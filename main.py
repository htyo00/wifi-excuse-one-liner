"""Entrypoint for the funniest one-line Wi-Fi excuse.

The router speaks for itself, deadpan: it dropped the call on purpose
because it only gets looked at when it stops working, and its lights
missed the attention. One line, punchline last, no second joke.
Writes the entry to /output/entry.txt (UTF-8, 103 characters).
"""

import os

ENTRY = (
    "Sorry, I dropped it on purpose: you only ever look at me when "
    "I stop working, and my lights missed you."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
