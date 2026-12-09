#!/usr/bin/env python3
"""The Drowned Left Sock.

One-line cat description for the make.fun bounty
"describe your cat in one line". The entry pairs a specific
look (cream coat, soot-black tail) with a nightly criminal
ritual and a trophy punchline, all in a single sentence.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Mochi, a cream cat with a soot-black tail, drags my left sock "
    "to her water bowl nightly, dunks it once, then sleeps on it "
    "like a trophy she personally drowned."
)


def validate(text: str) -> None:
    """Enforce the bounty gate: one line, 1-200 characters, trimmed."""
    if not isinstance(text, str) or not text:
        raise ValueError("entry must be a non-empty string")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"{len(ENTRY)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
