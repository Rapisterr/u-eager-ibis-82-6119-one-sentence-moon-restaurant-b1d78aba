#!/usr/bin/env python3
"""Print the one-sentence Moon restaurant review to stdout.

Pure standard library, print-only: reads entry.txt next to this file
and writes its contents to stdout. No file I/O beyond the read, no
writes, no network, no third-party imports.
"""

from pathlib import Path


def main() -> None:
    # The review lives in entry.txt next to this file; the harness
    # captures stdout as /output/entry.txt, so print it verbatim.
    text = Path(__file__).parent.joinpath("entry.txt").read_text(encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
