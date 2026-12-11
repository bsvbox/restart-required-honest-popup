#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest 'Restart Required to Install Updates'
popup line to /output/entry.txt. Deterministic: same output on
every run, no clock, no randomness, no network.

Gate: the line is one UTF-8 line of 177 characters (limit 199),
naming the exact worst moment: 40 unsaved tabs, 60 seconds left,
and the 3-hour spreadsheet about to die.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs will "
    "close in 60 seconds, including the spreadsheet you spent 3 hours "
    "on. The update cannot wait. Your work could have."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
