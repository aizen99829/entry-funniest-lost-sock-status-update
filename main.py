#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Funniest Lost Sock Status Update — make.fun bounty entry.

A single-line status update written from the point of view of the
lost sock itself. One line only: no thread, no image, no extra text.
"""

from pathlib import Path

# The entry: one status update, 111 characters (limit 120).
# Premise: the sock is not asking to be found — it has moved on,
# or at least it wants its pair to think so.
ENTRY = (
    "Day 47 behind the dryer: I've started over as a dust bunny's "
    "roommate. Tell my pair I've moved on. (I haven't.)"
)


def main() -> None:
    """Write the single-line entry to /output/entry.txt."""
    assert len(ENTRY) <= 120, "entry exceeds the 120-character limit"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
