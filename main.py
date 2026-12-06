"""Drop It Like It's Prod — one-line excuse after dropping prod.

The DROP itself ran flawlessly. That is the whole problem: the command
did exactly what it was told, in 0.04 seconds, with zero errors, against
the database it should never have touched.
"""

import os
import sys

LINE = "DROP DATABASE prod completed in 0.04 seconds with zero errors — the only issue is that prod was the production database, and my backup plan is a README that says 'TODO: set up backups'."


def validate(text):
    """Check the entry line: 1-280 chars, a single line, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1..280 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return True


def main():
    """Validate the line, write it to entry.txt, and print its length."""
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
