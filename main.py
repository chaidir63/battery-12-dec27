#!/usr/bin/env python3
"""Battery excuse entry: champion line verbatim."""

import os
import sys

TEXT = "47 tabs, one recipe, zero strategy—and you ask why I'm at 12%? Audacity."

# --- validation ---
def validate(text: str) -> None:
    """Gate: 1..140 characters, not only whitespace."""
    if not (1 <= len(text) <= 140):
        sys.exit(f"FAIL: length {len(text)} outside 1..140")
    if not text.strip():
        sys.exit("FAIL: only whitespace")


validate(TEXT)

CANDIDATE_PATHS = ("/output/entry.txt", "./output/entry.txt")


# --- write output ---
for path in CANDIDATE_PATHS:
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
        print(f"WROTE {path} ({len(TEXT)} characters)")
        break
    except Exception:
        continue
else:
    sys.exit("FAIL: could not write to any candidate path")
