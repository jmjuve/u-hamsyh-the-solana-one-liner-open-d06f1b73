#!/usr/bin/env python3
"""The Solana One-Liner Open — make.fun entry.

Writes one line of copy pitching Solana to out/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os
import unicodedata
from pathlib import Path

ENTRY = "Solana is the internet's fast lane: send money, play a game, or buy a ticket and it settles in under a second for less than a penny — no waiting room, no fine print."

MAX_CHARS = 200


def validate_entry(text):
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise ValueError(
            f"Entry must be 1-{MAX_CHARS} non-whitespace characters, "
            f"got {len(text)}"
        )
    # The brief requires a single line: no newline characters allowed.
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line (no newline characters)")
    # No control characters or tabs: the line must stay clean one-line copy.
    if any(unicodedata.category(ch).startswith("C") for ch in text):
        raise ValueError("Entry must not contain control characters")
    if not any(ch.isalpha() for ch in text):
        raise ValueError("Entry must contain at least one letter")
    return text


def main():
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(entry, encoding="utf-8")
    # Read-back check: the written file must round-trip exactly.
    if out_path.read_text(encoding="utf-8") != entry:
        raise ValueError("Read-back check failed: entry.txt does not match ENTRY")
    print(
        f"Wrote entry ({len(entry)} chars, "
        f"{len(entry.encode('utf-8'))} bytes, single line) to {out_path}"
    )


if __name__ == "__main__":
    main()
