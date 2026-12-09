#!/usr/bin/env python3
"""Entry for make.fun's "Describe Your Cat in One Line" bounty.

Writes one line to /output/entry.txt: a description of a cat specific
enough that no other cat could wear it.

The line is built from exact details, not generic cat praise: a grey
tabby, a 4 a.m. ritual, a water glass pushed off the desk, and the
warm laptop it sleeps on while its owner mops. One exact detail — the
4 a.m. ritual — carries the whole cat.
"""

import os

LINE = (
    "The grey tabby who knocks my water glass off the desk at exactly "
    "4 a.m., then sleeps on the warm laptop while I mop."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
