#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one sentence to /output/entry.txt: a warning to my
past self not to sell Bitcoin at the bottom to buy back lower.

Deterministic: no input, no network, no randomness, no time.
Standard library only.
"""

import os
from pathlib import Path

ENTRY_A = "Past me, don't sell your Bitcoin at $16,000 to buy back lower — it never goes lower, "
ENTRY_B = "it goes to $70,000, and you'll spend three years telling people you planned it."

ENTRY = ENTRY_A + ENTRY_B

MAX_CHARS = 280


def validate_entry(text: str) -> list:
    """Check the entry against the gate and the brief, return its words.

    The gate allows 1-280 characters and rejects whitespace-only text;
    the brief wants exactly one sentence, one line, nothing else.
    """
    words = text.split()
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert text.endswith("."), "entry must end with a period"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only white space"
    return words


def main() -> None:
    # Fail loudly here instead of after submission.
    words = validate_entry(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} characters, {len(words)} words)")


if __name__ == "__main__":
    main()
