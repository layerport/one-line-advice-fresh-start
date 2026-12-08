#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The line is one sentence, plain words, something a person beginning
again can act on today: start small, in the direction of the person
they want to become, and let that one act be the beginning.
"""

import os
from pathlib import Path

# The entry: one sentence of advice for someone starting over.
ENTRY = (
    "Today, do one small thing the person you want to become "
    "would do, and let that be the start."
)


def main() -> None:
    """Write the entry line to the output directory, no trailing newline."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Gate: 1-120 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
