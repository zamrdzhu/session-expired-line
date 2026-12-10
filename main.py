"""The one line a login screen says when your session dies mid-sentence.

Prints the line to stdout and writes the exact same line, with no
trailing newline, to /output/entry.txt. Standard library only, no
network access, no files read — the line is a constant in this file.
The 199-character gate is checked on every run so an over-long edit
can never slip through silently. The line itself is one string
constant: nothing is read, generated, or fetched at run time.
"""

import os
import sys

LINE = (
    "Your session expired mid-sentence, and your unsaved work went "
    "with it. Please log in again \u2014 the login screen is a stranger "
    "now, and the only thing that still knows you is the password you "
    "forgot."
)


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        print(f"error: line is {len(LINE)} chars, must be 1-199",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
