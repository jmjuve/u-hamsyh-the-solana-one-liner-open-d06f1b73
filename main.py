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


def _check_length(text):
    if not text.strip():
        raise ValueError("Entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry must be at most {MAX_CHARS} characters, got {len(text)}")


def _check_single_line(text):
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must stay on one line (no newline characters)")


def _check_no_controls(text):
    bad = [ch for ch in text if unicodedata.category(ch).startswith("C")]
    if bad:
        raise ValueError(f"Entry must not contain control characters (found {len(bad)})")


def _check_has_letter(text):
    if not any(ch.isalpha() for ch in text):
        raise ValueError("Entry needs at least one letter")


def validate_entry(text):
    for check in (_check_length, _check_single_line, _check_no_controls, _check_has_letter):
        check(text)
    return text


def _output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path(__file__).resolve().parent / "out" / "entry.txt"


def main():
    entry = validate_entry(ENTRY)
    out_path = _output_path()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(entry, encoding="utf-8")
    # Read-back check: the written file must round-trip exactly.
    if out_path.read_text(encoding="utf-8") != entry:
        raise ValueError("Read-back mismatch: entry.txt differs from ENTRY")
    print(
        f"Wrote entry ({len(entry)} chars, "
        f"{len(entry.encode('utf-8'))} bytes, single line) to {out_path}"
    )


if __name__ == "__main__":
    main()
