#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue (make.fun).

Prints exactly three short steps for rescuing the clean top layer of
rice whose bottom has burnt, and writes the same text to
``/output/entry.txt`` for the contest gate (1-280 characters total).
"""

from pathlib import Path

MAX_LENGTH = 280

ENTRY = (
    "1. Spoon only the clean top rice into a fresh bowl; never scrape "
    "the burnt bottom or black flakes. 2. Lay a slice of white bread "
    "on top, cover 5 minutes to absorb the burnt smell, then discard "
    "it. 3. Fluff gently and serve dry—no added water, no mush."
)


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it satisfies the contest rules.

    The gate accepts 1-280 characters total, and the brief asks for
    exactly three steps, so fail loudly if a future edit breaks the
    length limit, drops a numbered step, or adds a stray newline.
    """
    if not 1 <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} chars; limit is 1-{MAX_LENGTH}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single block of text")
    for marker in ("1. ", "2. ", "3. "):
        if entry.count(marker) != 1:
            raise ValueError(f"entry must contain exactly one {marker!r} step")
    if not entry.startswith("1. "):
        raise ValueError("entry must start with step 1")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    print(entry)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
