#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue (make.fun).

Prints exactly three short steps for rescuing the clean top layer of
rice whose bottom has burnt, and writes the same text to
``entry.txt`` in ``MAKEFUN_OUTPUT_DIR`` if set, otherwise to
``/output/entry.txt`` when ``/output`` exists, for the contest gate
(1-280 characters total).
"""

import os
from pathlib import Path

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
    length limit or drops/duplicates a numbered step marker.
    """
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry is {len(entry)} chars; limit is 1-280")
    for marker in ("1.", "2.", "3."):
        if entry.count(marker) != 1:
            raise ValueError(f"entry must contain exactly one {marker!r} step")
    return entry


def main() -> None:
    validate(ENTRY)
    print(ENTRY)
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        output_dir = Path(env_dir)
    elif Path("/output").exists():
        output_dir = Path("/output")
    else:
        output_dir = None
    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
