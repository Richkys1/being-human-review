#!/usr/bin/env python3
"""One-line product review of being human.

Gate: /output/entry.txt must be 1-180 chars.
Judge brief: single sentence, 25 words or fewer, closes with a star
rating, funniest first, fresh angle, economy of words.

Drafts considered (kept for the record, not shipped):
- "Customer support is just my mother saying 'have you tried
  sleeping?' and somehow she's always right, ★★★☆☆."  (warm, soft)
- "Five-star concept, but mine came with anxiety, a bad back, and a
  subscription to bills I never ordered, ★★☆☆☆."  (good, longer)
- "No return policy, knees crack like bubble wrap, and every update
  just adds another bill, ★★☆☆☆."  (simile lands, beats looser)
The survivor packs four beats -- free trial, auto-renew, knees,
character development -- into the fewest words, and the one star
is part of the punchline rather than decoration.
"""

import os
import sys

LINE = (
    "Great free trial, but adulthood auto-renewed, broke my knees, "
    "and called the pain character development, ★☆☆☆☆."
)


def validate(text: str) -> None:
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry must be 1-180 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be <=25 words, got {len(words)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence ending in '.'")
    if "★" not in text:
        raise ValueError("entry must close with a star rating")


def main() -> int:
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars, {len(LINE.split())} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
