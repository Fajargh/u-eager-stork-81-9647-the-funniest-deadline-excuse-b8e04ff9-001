#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun bounty entry.

Writes one line (at most 120 characters): the funniest excuse a human
gives for missing a deadline. The program is fully deterministic: it
always writes the exact same bytes, so repeated runs are byte-identical.

Output: /output/entry.txt (or $OUTPUT_PATH when set, for local testing).
"""

import os

ENTRY = (
    "I finished it on time, then my cat walked across the keyboard "
    "and submitted my grocery list instead."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    if not (1 <= len(ENTRY) <= 120):
        raise ValueError(f"entry must be 1-120 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # Write the line exactly, with no trailing newline: the gate counts
    # every character in the file, so the file must hold the line and
    # nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
