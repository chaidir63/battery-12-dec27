#!/usr/bin/env python3
"""Battery excuse entry: champion line verbatim.

Joke anatomy — 47 tabs open and a half-built recipe are the chaotic
setup of a phone drowning in browser tabs while the user pokes around
a cooking website.  The punch line flips the blame: the *audacity*
of the device (not the user) is the only thing still fully charged.
Last words do the work — dry, deadpan, battery-voice snark.
"""

import os
import sys

TEXT = "I'm at 12%: 47 tabs, one recipe, zero strategy. Your audacity is the only thing fully charged."


def check_line(text: str) -> None:
    """Gate: single line, 1..140 characters, not whitespace-only."""
    if "\n" in text or "\r" in text:
        sys.exit("FAIL: embedded newlines not allowed (one-line gate)")
    if not (1 <= len(text) <= 140):
        sys.exit(f"FAIL: length {len(text)} outside 1..140")
    if not text.strip():
        sys.exit("FAIL: only whitespace")


check_line(TEXT)

CANDIDATE_PATHS = ("/output/entry.txt", "./output/entry.txt")


def emit(path: str) -> None:
    """Write TEXT to *path*; raise on failure."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"WROTE {path} ({len(TEXT)} characters)")


def main() -> None:
    last_error = None
    for path in CANDIDATE_PATHS:
        try:
            emit(path)
            return
        except Exception as e:
            last_error = e
            continue
    sys.exit(f"FAIL: could not write to any candidate path; last error: {last_error}")


if __name__ == "__main__":
    main()
