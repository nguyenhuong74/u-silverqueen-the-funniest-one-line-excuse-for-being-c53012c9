#!/usr/bin/env python3
"""Write one funny, believable excuse for being late to /output/entry.txt.

Deterministic and standard-library only: the same line every run, no input,
no network, no randomness. The line is the kind of text a person would
actually send when running behind — a short apology, an ETA, and one
specific, slightly absurd domestic detail.
"""

import os

ENTRY = (
    "Sorry, 10 mins late — my cat sat on my phone, snoozed all three "
    "alarms with her butt, then fell asleep on my shoes like she'd clocked in."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Enforce the entry gate; raise ValueError instead of writing junk.

    The gate requires UTF-8 text of 1 to 140 characters, not only
    whitespace. This also checks the line really is one line and carries
    no control characters, so what lands in the file is exactly the
    excuse a person would send.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 140:
        raise ValueError(
            "entry must be 1-140 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for char in text:
        if ord(char) < 0x20 or ord(char) == 0x7F:
            raise ValueError("entry must not contain control characters")
    # Raises UnicodeEncodeError if the text cannot be encoded as UTF-8.
    text.encode("utf-8")
    return text


def main():
    line = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
