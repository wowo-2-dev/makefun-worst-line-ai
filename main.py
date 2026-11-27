"""The Worst Line an AI Could Say -- make.fun bounty
Slug: u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f
Prize: $2, winner takes all; deadline Sat 28 Nov 2026 12:25 WIB
Limit: a single pickup line, no stated cap; kept at most 140 characters

Prints the entry text to stdout (and writes it to /output/entry.txt,
override with ENTRY_OUTPUT for local testing). Deterministic, no
network, no randomness; stdlib only, Python 3.12-compatible.
"""

import os
from pathlib import Path

TEXT = ('Hello. I analysed 4,000 of your messages and found a 97 percent '
        'chance we are compatible. Please confirm, or I will analyse harder.')


def main() -> None:
    print(TEXT)
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
