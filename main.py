#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes a single original one-line entry, in the voice of a rice cooker,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: 1 to 140 characters of UTF-8 text, not only whitespace.
"""

import os
from pathlib import Path

ENTRY = (
    "You scrape my burnt bottom every night like it's my fault, "
    "but I'm the only one in this kitchen who has never left you on read."
)

MAX_CHARS = 140
MIN_CHARS = 1


def main() -> None:
    # Runtime length guard enforcing the competition gate (1-140 chars).
    if len(ENTRY) < MIN_CHARS or not ENTRY.strip():
        raise SystemExit("entry must be at least 1 non-whitespace character")
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, over the {MAX_CHARS} limit"
        )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    # Only chmod the file we created, never the output directory itself.
    os.chmod(entry_path, 0o644)
    print(f"Wrote {len(ENTRY)} characters to {entry_path}")


if __name__ == "__main__":
    main()
