#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest entry."""

from pathlib import Path

ENTRY = "Sorry I'm late, my cat sat on my shoes like a tiny bouncer: 'Not on the list.' I paid the cover charge in treats."
OUTPUT = Path("/output/entry.txt")


# Velvet-rope check at the shoe rack: the excuse clears the door only if it fits.
def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit(f"entry length {len(ENTRY)} is outside the 1-160 character limit")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
