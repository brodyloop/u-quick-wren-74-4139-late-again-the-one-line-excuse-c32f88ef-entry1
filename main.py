#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun bounty entry.

Writes one sentence — the funniest single excuse for arriving late —
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), validating the
competition gate (1-140 chars, exactly one sentence, not only whitespace)
before writing.
"""

import os
import re
import sys

LINE = "The lift trapped me between floors with a man practising saxophone, and neither of us could leave."


def is_one_sentence(text: str) -> bool:
    """True if text is a single sentence: one terminal punctuation mark,
    at the very end, with no other sentence-ending punctuation inside."""
    stripped = text.strip()
    if not stripped:
        return False
    # Exactly one sentence terminator, and it must be the final character.
    terminators = re.findall(r"[.!?]", stripped)
    return len(terminators) == 1 and stripped[-1] in ".!?"


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not is_one_sentence(text):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and re-validate what actually landed on disk, so a
    # partial write or encoding slip can never pass silently.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("read-back mismatch: entry.txt does not match LINE")
    validate(written)
    print(f"wrote {len(LINE)} chars to {path} (read-back verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
