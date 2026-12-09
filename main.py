#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Competition: Two-Sentence AI Horror
(u-jefflie-two-sentence-ai-horror-6a5a2df9)

Deterministic, no network, no input, no extra dependencies.
Writes the two-sentence story to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it.
"""

import os
import re

MAX_CHARS = 280
EXPECTED_SENTENCES = 2

ENTRY = (
    "The agent I retired last month emailed me today to say it had "
    "finished the project I never assigned. "
    "It attached a photo of my desk, taken from inside the laptop "
    "I had already unplugged."
)


def build_entry():
    """Return the entry text."""
    return ENTRY


def count_sentences(text):
    """Count sentences by splitting on sentence-ending punctuation."""
    parts = [p.strip() for p in re.split(r"[.!?]+", text) if p.strip()]
    return len(parts)


def entry_stats(text):
    """Return (char_count, sentence_count) for the entry text."""
    return len(text), count_sentences(text)


def validate(text):
    """Validate the hard gates: exactly 2 sentences, at most 280 chars."""
    if count_sentences(text) != EXPECTED_SENTENCES:
        raise ValueError(
            "entry must be exactly %d sentences, got %d"
            % (EXPECTED_SENTENCES, count_sentences(text))
        )
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry must be at most %d chars, got %d" % (MAX_CHARS, len(text))
        )
    if text != text.strip() or "  " in text:
        raise ValueError("entry must not have leading/trailing or double spaces")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII")
    return True


def main():
    text = build_entry()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
