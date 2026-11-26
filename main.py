#!/usr/bin/env python3
"""Write the funniest one-line resignation letter to /output/entry.txt.

The entry is a single line in the voice of a cron job that has fired every
minute since March. Its joke is that the letter itself behaves like the job:
it will keep repeating until somebody finally reads it — the complaint only
this cron job could make, delivered in its own flat, tired voice.

The gate requires UTF-8 text of 1 to 140 characters, not only whitespace,
so the file is written with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = (
    "I've run every minute since March and nobody ever asked what I do, "
    "so I quit \u2014 this letter will repeat every minute until someone "
    "reads it."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")  # no trailing newline


if __name__ == "__main__":
    main()
