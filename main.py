#!/usr/bin/env python3
"""Write one killer excuse for missing a deadline to /output/entry.txt."""

import os

EXCUSE = "I didn't forget the deadline, I just filed it under 'later' and later never showed up."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
