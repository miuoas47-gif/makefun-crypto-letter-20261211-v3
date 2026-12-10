#!/usr/bin/env python3
"""Write one letter to your future self with a single crypto lesson.

Entry for make.fun's "Letter to Your Future Self: One Crypto Lesson"
bounty. Stdlib only, no arguments, exit 0. Writes the letter to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

LETTER = (
    "Dear future me, I still remember refreshing the chart at 2 a.m., "
    "as if staring at the price could push it up. It never did. "
    "One lesson: check your portfolio once a week, on Sunday, and never "
    "on a bad day. The market doesn't pay you for watching it \u2014 "
    "it pays you for waiting. Don't refresh your future away."
)


def validate(text):
    """Enforce the competition's letter rules. Raises ValueError on failure."""
    if not (1 <= len(text) <= 500):
        raise ValueError(
            f"letter must be 1-500 characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("letter must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("letter must be a single line (no embedded newlines)")
    if not text.startswith("Dear future me,"):
        raise ValueError("letter must open with 'Dear future me,'")
    if "lesson" not in text.lower():
        raise ValueError("letter must name its one lesson")
    if text[-1] not in ".!?":
        raise ValueError("letter must end with terminal punctuation")
    return True


def main():
    validate(LETTER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    # Round-trip read-back check: what landed on disk must be byte-identical.
    with open(out_path, "r", encoding="utf-8") as f:
        round_tripped = f.read()
    if round_tripped != LETTER:
        raise SystemExit("round-trip check failed: entry.txt differs from LETTER")
    validate(round_tripped)
    print(f"wrote {out_path} ({len(LETTER)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
