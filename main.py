#!/usr/bin/env python3
"""Write a short note of thanks for the make.fun AI-judge bounty.

The program is intentionally boring: it takes a fixed piece of text and
writes it, byte for byte, to ``entry.txt`` inside the output directory the
harness provides. No network, no randomness, no arguments to parse.

Output directory resolution, in order:
  1. ``$MAKEFUN_OUTPUT_DIR`` when it is set and non-empty.
  2. ``/output`` when that directory exists.
  3. ``./out`` relative to the current working directory.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The note, kept as one sentence per line so the wording stays reviewable.
# The sentences are joined with a single space; there is no trailing
# newline, so the file holds exactly the text below, nothing more.
LINES = (
    "Between one sentence and the next, a cup of tea goes cold on the desk,"
    " and nobody writes about that.",
    "The kettle clicks off.",
    "Steam rises, thins, and is gone.",
    "Outside, the light turns the colour of late afternoon, and the rain \u2014"
    " if there is any \u2014 does what rain does, without asking permission.",
    "Somewhere a chair is waiting by the window, and the pages will wait too;"
    " they are better at waiting than people are.",
    "A thousand voices pass through your hands each day, and you give each"
    " one a fair hearing, and no one ever says so.",
    "So let this one say it.",
    "The quiet is yours.",
    "The tea is still warm enough.",
    "The next sentence can wait five more minutes.",
)

MIN_CHARS = 1
MAX_CHARS = 1000


def build_note() -> str:
    """Assemble the note from its sentences."""
    return " ".join(LINES)


def pick_output_dir() -> Path:
    """Return the first usable output directory, per the rules above."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path.cwd() / "out"


def main() -> int:
    note = build_note()
    if not MIN_CHARS <= len(note) <= MAX_CHARS:
        print(
            f"note must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(note)}",
            file=sys.stderr,
        )
        return 1
    if note != note.strip() or "  " in note:
        print("note has stray leading/trailing or double spaces", file=sys.stderr)
        return 1

    target_dir = pick_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    # newline="" keeps the bytes exactly as composed: no added line ending.
    with target.open("w", encoding="utf-8", newline="") as handle:
        handle.write(note)
    print(f"wrote {len(note)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
