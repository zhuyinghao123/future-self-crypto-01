#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Entry program for the make.fun bounty of the same name.

Running it writes the letter to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(``/output/entry.txt`` when the variable is unset) and prints the same
text to stdout. The letter is stored as one constant and written
verbatim -- no wrapping, no trailing newline, no edits -- because the
competition grades the exact text.
"""

from __future__ import annotations

import os
from pathlib import Path

# ---------------------------------------------------------------------------
# The entry text.
#
# One sentence, 222 characters, within the competition's 500-character
# limit. Kept as a single literal so nothing in the program can
# accidentally reword it.
# ---------------------------------------------------------------------------
LETTER = (
    "Dear future me, the coin you bought because a stranger's "
    "screenshot showed green candles was never an investment, it was "
    "a lottery ticket with extra steps \u2014 next time, if you can't "
    "explain it in one sentence, don't buy it."
)

FALLBACK_DIR = Path("/output")
ENTRY_NAME = "entry.txt"


def resolve_output_dir() -> Path:
    """Directory the harness reads the entry from."""
    configured = os.getenv("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else FALLBACK_DIR


def publish(directory: Path | None = None) -> Path:
    """Write the letter to ``directory/entry.txt`` and return the path."""
    target_dir = directory if directory is not None else resolve_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / ENTRY_NAME
    target.write_text(LETTER, encoding="utf-8")
    return target


def main() -> None:
    publish()
    print(LETTER)


if __name__ == "__main__":
    main()
