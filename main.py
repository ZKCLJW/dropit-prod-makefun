#!/usr/bin/env python3
"""Drop It Like It's Prod — a one-line excuse after dropping prod.

Writes a single 185-character line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(or ``/output/entry.txt`` when that variable is unset).

Python 3.13, standard library only, deterministic, no network access.
"""

import os
import sys

ENTRY_LINE = "DROP DATABASE prod completed in 0.04 seconds with zero errors — the only issue is that prod was the production database, and my backup plan is a README that says 'TODO: set up backups'."

MAX_CHARS = 280


def validate(line: str) -> bool:
    """Return True only if ``line`` is a single non-blank line of 1-280 chars."""
    if not isinstance(line, str):
        return False
    if not 1 <= len(line) <= MAX_CHARS:
        return False
    if "\n" in line or "\r" in line:
        return False
    if not line.strip():
        return False
    return True


def output_path() -> str:
    """Resolve the entry output path from the environment, with a default."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    """Validate the entry line, write it out, and print its character count."""
    if not validate(ENTRY_LINE):
        print("entry line failed validation", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    print(f"wrote {len(ENTRY_LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
