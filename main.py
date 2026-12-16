#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up — make.fun entry for u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698.

Writes the chosen line to /output/entry.txt (no trailing newline) and prints
it to stdout. Gate: 1-280 characters; this line is 173. Python 3 stdlib
only, deterministic.
"""
import os
from pathlib import Path

ENTRY = 'Stay. The blanket just reached perfect temperature, the pillow has memorized your head, and getting up now would waste the exact warmth you complained about missing all day.'


def main() -> None:
    # Normalize once so the file and stdout can never drift apart, and
    # fail loudly rather than submit an out-of-gate or multi-line entry.
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= 280, f"entry length {len(entry)} outside 1-280 gate"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(entry, encoding="utf-8")
        out.chmod(0o644)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
