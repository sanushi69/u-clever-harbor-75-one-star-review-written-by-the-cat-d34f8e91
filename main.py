#!/usr/bin/env python3
"""Entry 2 for the make.fun bounty 'One-Star Review, Written by the Cat'.

Writes one short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

The joke: the cat has been watching its owner pet a computer mouse all day
and, being a cat, did the only sensible thing - it hunted it. The mouse
turned out to be plastic. A total reset from entry 1: no IT ticket, no
keyboard-as-bed, no "ticket closed" - a different comic engine entirely.
"""

import os

REVIEW = (
    "One star. His mouse never runs or squeaks, yet he pets it all day. "
    "I caught it once. It tasted like plastic."
)


def main() -> None:
    # Gate self-check, mirroring the bounty gate: 1-130 chars, not blank.
    text = REVIEW.strip()
    if not text or len(text) > 130:
        raise SystemExit(f"refusing to write invalid entry ({len(text)} chars)")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
