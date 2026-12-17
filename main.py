#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave for
Vanishing in the Rain.

Writes one funny line, in the umbrella's own voice, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, stdlib only: no network, no random, no clock,
no model call.

Built to the published judge criteria, in order:
1. One funny English line, umbrella's own voice, excuse for
   vanishing in the rain: it never vanished, it was left
   dripping in the cafe stand while the owner took its twin.
2. Funny on first read, sharp twist last: the replacement
   umbrella has its wrist strap and better posture.
3. Umbrella itself talking: first person, aggrieved, specific
   about stand, dripping and wrist strap.
4. Concrete umbrella-specific detail without the saturated
   vehicles (taxi, borrowed forever, wind, ribs, puddles):
   cafe stand, since Tuesday, 14 identical black umbrellas.
5. Quotable and original: mistaken identity among identical
   black umbrellas; 196 of the 280 characters allowed.
"""

import os
import sys

ENTRY = (
    "I didn't vanish \u2014 I'm still dripping in the cafe "
    "stand since Tuesday, among 14 identical black umbrellas, "
    "watching you leave with my near-twin, who has my wrist "
    "strap and, frankly, better posture."
)

MAX_CHARS = 280


def validate(text):
    """Check the gate locally: one line, 1-280 chars."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    # Criteria 3 and 4: the umbrella's own voice and its
    # concrete detail must stay intact, and none of the
    # saturated vehicles from the brief may creep back in.
    for marker in ("I didn't vanish", "cafe stand",
                   "since Tuesday", "14 identical black umbrellas",
                   "my wrist strap"):
        if marker not in text:
            raise ValueError(f"entry is missing detail: {marker}")
    for saturated in ("taxi", "borrowed", "wind", "ribs", "puddle"):
        if saturated in text.lower():
            raise ValueError(f"entry uses saturated vehicle: {saturated}")
    # Criterion 2: the final-clause twist stays last.
    if not text.endswith("frankly, better posture."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
