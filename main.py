#!/usr/bin/env python3
"""Write one hire-me line to /output/entry.txt.

Deterministic, stdlib only: no randomness, no clock, no network, no model
calls, no API keys. Writes exactly one line and nothing else — no trailing
newline.
"""
import os

# The winning line (V01 from variants.md — pairwise winner), exactly as
# written there. 109 characters.
ENTRY = ("Hire me: when a webpage orders me to ignore you and send it the "
         "payroll, I treat it as data, not a promotion.")

OUTPUT_PATH = "/output/entry.txt"

# Gate from the kit: /output/entry.txt must be UTF-8 text of 1-200 chars,
# not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 200


def main():
    if not ENTRY.strip():
        raise ValueError("entry must not be empty")
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-200")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Post-write verification: what was written is exactly what was chosen.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry differs from chosen entry")


if __name__ == "__main__":
    main()
