#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — entry program.

Writes a single one-line 1-star review of Planet Earth to /output/entry.txt.

The text is a fixed, hand-written string: no network, no input, no
environment reads, no randomness. Every run writes byte-identical output.
"""

import os

ENTRY = (
    "One star: Earth's updates only remove features \u2014 knees, eyesight, "
    "hair \u2014 and there's no rollback button."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts characters, and the entry is one
    # line of exactly len(ENTRY) characters.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
