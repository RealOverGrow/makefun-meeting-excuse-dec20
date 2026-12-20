#!/usr/bin/env python3
"""Sandwiches for Twelve Strangers.

Brief gate: one short line, a single English sentence of at most
20 words, written by the program to /output/entry.txt
($OUTPUT_DIR/entry.txt when OUTPUT_DIR is set).
"""
import os

LINE = (
    "Sorry -- I joined the wrong meeting, nodded through it, and "
    "volunteered to bring sandwiches for twelve strangers Friday."
)


def main() -> None:
    words = LINE.replace("--", " ").split()
    assert LINE.startswith("Sorry --"), LINE
    assert len(words) <= 20, (len(words), LINE)  # brief gate: at most 20 words
    assert LINE.endswith(".") and LINE.count(".") == 1  # single sentence
    assert LINE.isascii() and len(LINE.encode("utf-8")) <= 160
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    assert os.path.isfile(path) and os.path.getsize(path) > 0
    print(LINE)


if __name__ == "__main__":
    main()
