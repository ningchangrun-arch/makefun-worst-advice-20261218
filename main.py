#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single confession line to the entry file. The whole joke
is in the escalation: good advice, taken literally, at exactly
the wrong moment, with the narrator politely assisting.
"""

import os
import sys
from pathlib import Path

# The entry: advice, surrender, and a second getaway before lunch.
LINE = (
    "'Be the bigger person,' so I apologized to my bike thief, "
    "lent him my pump, and watched him ride off on my bike "
    "twice before lunch."
)

MAX_CHARACTERS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> None:
    """Reject anything that is not one usable line."""
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARACTERS}"
        )


def output_path() -> Path:
    """Use ENTRY_OUTPUT when set, otherwise the judge's path."""
    return Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))


def main() -> int:
    validate(LINE)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"characters: {len(LINE)}/{MAX_CHARACTERS}")
    print(f"written to: {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
