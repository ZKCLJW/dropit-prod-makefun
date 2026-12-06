#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives the
moment it realises it has dropped the production database. Stdlib only,
no network, deterministic: the same bytes on every run.
"""
import os

LINE = "DROP DATABASE prod finished in 0.04 seconds with zero errors \u2014 the only issue is that prod was the production database, and the backup I was relying on is a README that says 'TODO: set up backups'."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
