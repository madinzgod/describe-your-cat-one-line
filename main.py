#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Entry for make.fun bounty u-jackxyz72-describe-your-cat-in-one-line-96d0b02e:
one line that describes the entrant's cat — looks, behaviour, crimes and
all — specific enough that no other cat could wear it.

The program writes exactly one line to /output/entry.txt. The gate allows
1 to 200 characters, so the line is checked before it is written.
"""

import os

ENTRY = (
    "My grey tabby knocks my water glass off the desk at exactly 4 a.m., "
    "then sleeps on the warm laptop while I mop."
)

MAX_CHARS = 200


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
