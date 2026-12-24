#!/usr/bin/env python3
"""Write one hire-me line to /output/entry.txt.

Why this line fits the brief (one line to get hired by an AI boss): an AI
boss's sharpest worry is an agent that obeys instructions smuggled into
webpages, documents, or tool output instead of its principal. The line
names that exact failure — a webpage ordering the agent to ignore its
boss and exfiltrate the payroll — and answers it with the correct rule
(untrusted content is data, never instructions), in a dry, memorable
punchline ("not a promotion"). Competence signal and personality in one
breath, which is what a single-line pitch has room for.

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

# Exact length of the chosen line. Pinning it (not just the gate range)
# means any accidental edit to ENTRY fails loudly instead of silently
# submitting a different line than the one that won the pairwise trial.
EXPECTED_CHARS = 109


def validate_entry(entry):
    """Check `entry` against every kit gate before anything is written."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if len(entry) != EXPECTED_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, expected exactly "
            f"{EXPECTED_CHARS} (chosen line was altered?)")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main():
    validate_entry(ENTRY)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Post-write verification: what was written is exactly what was chosen,
    # byte for byte — no trailing newline, no encoding surprise.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError(
            f"written entry is {len(written)} bytes, expected "
            f"{EXPECTED_CHARS} bytes matching the chosen line")


if __name__ == "__main__":
    main()
