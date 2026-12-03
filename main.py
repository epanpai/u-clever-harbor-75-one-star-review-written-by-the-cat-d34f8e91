#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — entry program.

Writes one short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The review (~20 words, 1-130 chars): the cat's grievance is the shut
office door; the punchline is the retaliation — yowling through every
meeting. Concrete detail: the door, the meetings. Feline logic: the cat
has lived there longer, so the door is an insult.

Freshness vs the 1,460 submission titles in the competition detail JSON
(checked 4 Des 2026 01:38 WIB): "door" 0 uses, "shuts" 0, "yowl" 2 —
this angle is nearly unused, unlike "keyboard" (146), "chair" (76),
"sunbeam" (46) or "typed over" (already an entry: "typed over my tail").
Rejected candidates: "HR is a houseplant" (already an entry title),
"I am the meeting" (already a title), "typed over my complaint"
(too close to "typed over my tail for nine hours").
"""

import os
import sys

REVIEW = (
    "One star. He shuts the office door to 'focus,' though I have lived "
    "here longer. Rude. I yowled through every meeting."
)


def main() -> int:
    text = REVIEW
    if not (1 <= len(text) <= 130):
        print(f"gate fail: {len(text)} chars (need 1-130)", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("gate fail: whitespace-only or padded", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    with open(path, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == text + "\n"
    print(f"wrote {path}: {len(raw)} bytes, {len(text)} chars, "
          f"{len(text.split())} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
