#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Cold-Email Subject Line Formula — make.fun entry.

Writes the formula plus filled example to entry.txt in
$MAKEFUN_OUTPUT_DIR (default /output), validating the
1-280 character gate and the under-40-words brief limit.
"""

import os
from pathlib import Path

# Four reusable slots — number, result, company, removed cost —
# then a filled example a busy stranger can judge in one glance.
# Final text: 117 chars, 21 words — both caps checked below.
ENTRY = (
    "[Number] [result] for [company], no [common cost]: "
    "\"23% more demo bookings for Acme, no new ad spend — "
    "worth a look?\""
)
MAX_CHARS = 280  # sealed gate limit for this bounty
MAX_WORDS = 39  # brief: under 40 words total


def validate(text: str) -> None:
    """Enforce the sealed gate plus the brief's word cap."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry must be under 40 words, got {len(text.split())}")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    """Validate, write entry.txt, and verify it round-trips."""
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    if out_path.read_text(encoding="utf-8") != ENTRY:
        raise RuntimeError("round-trip check failed: entry.txt does not match ENTRY")
    print(f"wrote {out_path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
