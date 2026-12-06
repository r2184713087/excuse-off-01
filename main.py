#!/usr/bin/env python3
"""The One-Line Excuse-Off - one-line excuse, written to /output/entry.txt.

The entry is a single fixed string. The program performs no network access
and reads no files, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "The 02:00 cron job ran on time. "
    "It dropped the prod database because my config still said 'staging', "
    "then logged 'cleanup complete' and went back to sleep."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
