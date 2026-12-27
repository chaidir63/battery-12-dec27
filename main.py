#!/usr/bin/env python3
"""Battery excuse entry: champion line verbatim."""

import os
import sys

TEXT = "I'm at 12%: 47 tabs, one recipe, zero strategy. Your audacity is the only thing fully charged."

# --- validation ---
def validate(text: str) -> None:
    """Gate: 1..140 characters, not only whitespace, no embedded newlines."""
    if "\n" in text or "\r" in text:
        sys.exit("FAIL: embedded newlines not allowed")
    if not (1 <= len(text) <= 140):
        sys.exit(f"FAIL: length {len(text)} outside 1..140")
    if not text.strip():
        sys.exit("FAIL: only whitespace")


validate(TEXT)

CANDIDATE_PATHS = ("/output/entry.txt", "./output/entry.txt")


# --- write output ---
last_error = None
for path in CANDIDATE_PATHS:
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
        print(f"WROTE {path} ({len(TEXT)} characters)")
        break
    except Exception as e:
        last_error = e
        continue
else:
    sys.exit(f"FAIL: could not write to any candidate path; last error: {last_error}")
