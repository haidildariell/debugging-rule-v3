#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes the chosen debugging rule (exactly one sentence, 1-200 chars)
to entry.txt in the output directory.
"""

import os
import sys

ENTRY_TEXT = (
    "Silent failure: `rg -n 'except.*:\\s*pass'` finds swallowed errors, "
    "so replace each hit with `log.exception(...); raise` and rerun until "
    "the failure screams instead of shrugging."
)

MAX_CHARS = 200
MIN_CHARS = 1
SENTENCE_TERMINATORS = (".", "!", "?")


def strip_code_spans(text):
    """Remove backtick-quoted code spans so dots inside code are ignored."""
    parts = text.split("`")
    return "".join(part for index, part in enumerate(parts) if index % 2 == 0)


def count_sentence_terminators(text):
    """Count sentence-ending punctuation outside code spans."""
    plain = strip_code_spans(text)
    return sum(plain.count(mark) for mark in SENTENCE_TERMINATORS)


def validate(text):
    """Return an error message string, or None when the text is valid."""
    if not text:
        return "entry text must not be empty"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "entry text must be %d-%d characters (%d)" % (
            MIN_CHARS, MAX_CHARS, len(text))
    if count_sentence_terminators(text) != 1:
        return "entry text must be exactly one sentence"
    if not text.rstrip().endswith(SENTENCE_TERMINATORS):
        return "entry text must end with sentence punctuation"
    return None


def main():
    error = validate(ENTRY_TEXT)
    if error is not None:
        print("validation failed: %s" % error, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")
    print("wrote %s (%d characters)" % (path, len(ENTRY_TEXT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
