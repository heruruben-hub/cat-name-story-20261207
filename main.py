#!/usr/bin/env python3
"""Write the one-line cat-name entry to entry.txt.

The entry is a single line of plain text (max 280 characters):
a cat's name plus the ridiculous reason behind it.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Kentang — he vanished as a kitten and we searched the whole house, "
    "until we heard purring from the potato sack and found him asleep "
    "on top of his namesakes."
)


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 280:
        print(
            f"error: entry must be 1-280 characters, got {len(ENTRY)}",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output_path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
