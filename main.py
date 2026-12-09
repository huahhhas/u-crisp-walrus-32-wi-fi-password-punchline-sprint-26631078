#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes a single original one-line joke about Wi-Fi passwords to
/output/entry.txt (or to $ENTRY_OUT when set, for local testing).

The joke, in full:

    I changed the Wi-Fi password to something unguessable: my own
    birthday. Nobody guessed it. Including me.

Why this line: the setup promises a clever, unguessable password and
the punchline snaps it twice — first nobody else can guess it, then
not even the person who chose it. The password itself is what the
joke turns on, and the line is short enough to retell in one breath.

Stdlib only. No network, no file reads, no secrets, no randomness:
the output is the same every run.
"""

import os
import sys

LINE = (
    "I changed the Wi-Fi password to something unguessable: "
    "my own birthday. Nobody guessed it. Including me."
)

DEFAULT_OUT = "/output/entry.txt"


def entry_line() -> str:
    """Return the entry line, checked against the scorer's gate."""
    line = LINE.strip()
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry line is {len(line)} chars, must be 1-140")
    return line


def main() -> int:
    out_path = os.environ.get("ENTRY_OUT") or DEFAULT_OUT
    line = entry_line()
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        # One trailing newline: the file is 105 bytes, so the line
        # stays inside the 1-140 character gate whether or not the
        # scorer counts the newline.
        f.write(line + "\n")
    # Read back what landed on disk: the grader judges the file, not
    # the string in memory, so a bad write must fail loudly here.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line + "\n":
        raise ValueError(f"read-back mismatch in {out_path}")
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
