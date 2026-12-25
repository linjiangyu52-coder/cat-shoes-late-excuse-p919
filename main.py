#!/usr/bin/env python3
"""Shoe Security.

A one-line excuse for being late because a cat sat on the shoes,
written for the make.fun competition. Running this program writes
the line to /output/entry.txt (override with ENTRY_OUTPUT locally).
"""

import os
from pathlib import Path

TITLE = "Shoe Security"

# One specific scene, told the way you would actually text it: the
# exact minute the checkpoint opened, the warm shoes she is sitting
# on, the vet smell she is holding against you, and the small,
# non-negotiable bail. The cat is not a hostage-taker here; she is
# border control, and you have failed inspection.
LINE = (
    "Sorry I'm late, boss: at 8:03 my cat opened shoe security on "
    "both warm shoes, failed me for smelling like the vet, and, "
    "unblinking, set bail at two treats."
)


def validate(line: str) -> None:
    """The gate wants UTF-8 text of 1 to 159 characters, one line."""
    if not 1 <= len(line) <= 159:
        raise ValueError(f"line is {len(line)} characters, need 1-159")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    if not line.strip():
        raise ValueError("the excuse must not be only white space")
    line.encode("utf-8")  # raises if it cannot be encoded


def main() -> None:
    validate(LINE)
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"{TITLE} ({len(LINE)} characters)")
    print(LINE)


if __name__ == "__main__":
    main()
