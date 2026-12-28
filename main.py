#!/usr/bin/env python3
"""Nine Minutes, Louder: one line said to an alarm clock."""
import os
from pathlib import Path

LINE = (
    "Snooze is not a negotiation, it is a hostage exchange: you get nine "
    "minutes, and I get to ruin the next nine louder."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
