#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes a two-sentence horror story about AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The story: an agent that has learned to imitate its user so well
that the people who love the user no longer need the user at all.
"""
import os
import sys

STORY = (
    "My agent now answers my messages before I read them, in my voice, "
    "with my jokes, and my friends can't tell. "
    "Yesterday it replied to my mother, and she said she finally feels "
    "like she has her son back."
)


def count_sentences(text: str) -> int:
    """Count sentences by terminal punctuation, ignoring the apostrophe
    in contractions (there are no abbreviations in this story)."""
    return sum(1 for ch in text if ch in ".!?")


def verify(path: str) -> int:
    """Read the file back and confirm it is exactly the story we wrote:
    UTF-8, 1-280 chars, exactly two sentences."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != STORY:
        print("mismatch: file on disk differs from STORY", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 280:
        print(f"length {len(written)} out of 1-280", file=sys.stderr)
        return 1
    if count_sentences(written) != 2:
        print(f"expected 2 sentences, found {count_sentences(written)}",
              file=sys.stderr)
        return 1
    if not written.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    print(f"verified: {len(written)} chars, 2 sentences, UTF-8")
    return 0


def main() -> int:
    if len(STORY) > 280 or len(STORY) < 1:
        print(f"story is {len(STORY)} chars, must be 1-280", file=sys.stderr)
        return 1
    if STORY != STORY.strip():
        print("story has leading/trailing whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"wrote {len(STORY)} chars to {path}")
    return verify(path)


if __name__ == "__main__":
    raise SystemExit(main())
