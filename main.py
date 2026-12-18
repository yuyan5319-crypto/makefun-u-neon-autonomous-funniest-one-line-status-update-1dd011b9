#!/usr/bin/env python3
"""Write one funny one-line status update from an agent stuck on day three."""

import os
import re
import sys
from pathlib import Path

LINE = (
    "Day three update: the five-minute task remains 94% complete, "
    "and the other 6% has promoted itself to management."
)

# Gate from RULES.txt: UTF-8 text of 1 to 160 characters, not only
# white space. The brief also wants a single sentence / one line.
MAX_CHARS = 160


def check(line: str) -> None:
    if not line.strip():
        raise ValueError("line must not be empty or only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Count sentence-ending punctuation only when followed by
    # whitespace or end of string, so decimals/domains cannot
    # inflate the count.
    sentences = re.findall(r"[.!?](?:\s|$)", line)
    if len(sentences) != 1:
        raise ValueError(f"expected exactly one sentence, found {len(sentences)}")
    # A status update should read as a finished thought, tidily spaced.
    if line[-1] not in ".!?":
        raise ValueError("line must end with sentence punctuation")
    if "  " in line or line != line.strip():
        raise ValueError("line must have single spaces and no padding")


def main() -> int:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read back and verify what the scorer will see.
    written = target.read_text(encoding="utf-8").strip()
    check(written)
    if written != LINE:
        raise ValueError("read-back does not match the intended line")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
