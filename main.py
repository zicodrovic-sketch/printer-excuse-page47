#!/usr/bin/env python3
"""Printer Excuse — one-line entry for the make.fun bounty.

The printer, in first person, explains page 47: it choked on the
bibliography because the sheet it was fed had been crumpled up and
then smoothed out again on the owner's knee. A petty, physical grudge.
"""

import os
import sys

ENTRY = (
    "Page 47 of 48, and I choked on the bibliography because you fed me "
    "the sheet you'd crumpled and smoothed on your knee."
)


def validate(entry: str) -> None:
    """Enforce the bounty gate: exactly one line, 1-160 characters."""
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not (1 <= len(entry) <= 160):
        raise ValueError(f"entry must be 1-160 chars, got {len(entry)}")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
