#!/usr/bin/env python3
"""haunted-server-sign: one funny line for the door of a haunted server room.

Writes the sign to /output/entry.txt (or $ENTRY_OUTPUT) and prints it.
Deterministic: the same line, byte for byte, on every run.
"""

import os
import sys

# The line, drafted punch-word-first: the twist lands on the last word.
SETUP = "DO NOT REBOOT RACK 7."
PUNCH = "THE GHOST INSIDE HAS UNSAVED WORK."

SIGN = SETUP + " " + PUNCH


def build_sign() -> str:
    """Assemble the sign from its setup and its punch.

    Kept short on purpose: 56 characters, deadpan, no padding to the
    120 cap -- a sign has to read at a glance on a printed sheet.
    """
    return SIGN


def validate_sign(text: str) -> str:
    """The gate: 1-120 chars, UTF-8, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("sign must not be empty")
    if len(text) > 120:
        raise ValueError("sign exceeds 120 characters")
    text.encode("utf-8")
    return text


def main() -> int:
    sign = validate_sign(build_sign())
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(sign)
    print(sign)
    return 0


if __name__ == "__main__":
    sys.exit(main())
