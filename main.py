#!/usr/bin/env python3
"""Best Excuse Wins: write one deadline excuse to /output/entry.txt."""

from pathlib import Path

# One sentence, said out loud: three reminders, one shared decision.
LINE = "I set three reminders for the deadline, and all three of us agreed to ignore it."

OUT = Path("/output/entry.txt")


def write_entry() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
