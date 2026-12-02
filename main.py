#!/usr/bin/env python3
"""Apakah semua air sama? — make.fun one-line entry.

Writes a single witty Indonesian one-liner answering whether all water
is the same (and why) to /output/entry.txt, per the program/v1 harness.
"""

import os

LINE = (
    "Tidak \u2014 air mineral sok sehat, air keran sok bersih, "
    "dan air mata mantan tetap paling asin dari semuanya."
)


def main() -> None:
    # Self-check the program/v1 gate before writing: the entry must be
    # UTF-8 text, 1-140 characters, a single line, not only whitespace.
    if "\n" in LINE or not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise SystemExit("entry line must be 1-140 chars, single line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
