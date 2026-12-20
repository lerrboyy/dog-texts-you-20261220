#!/usr/bin/env python3
"""Writes one text message from a dog to its owner.

The dog counter-surfed the birthday cake, candle included, and has
drawn the only reasonable conclusion about whose birthday it is now.
"""

import os
from pathlib import Path

LINE = (
    "update: I ate the whole birthday cake off the counter, candle and all. "
    "I'm seven now. You can sing, but the wish is mine."
)


def check_gate(text: str) -> None:
    """Fail loudly rather than ship an entry the gate would refuse."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check_gate(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Clear the contents only; the output dir itself is a grader mount.
    for child in out_dir.iterdir():
        if child.is_file() or child.is_symlink():
            child.unlink()
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
