#!/usr/bin/env python3
"""Write one dying-phone joke to entry.txt.

The joke is a confession the phone has been politely withholding:
it spends its last percent of battery finally telling the truth.
"""

import os
from pathlib import Path

LINE = (
    "I'm at 3%, so before I die: your group chat muted you "
    "months ago, and I've been carrying that secret alone."
)


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    # The contest gate: one non-empty line, at most 140 characters.
    assert LINE.strip(), "the line must not be blank"
    assert "\n" not in LINE, "the entry must stay on a single line"
    assert len(LINE) <= 140, f"line is {len(LINE)} characters, over the limit"

    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
