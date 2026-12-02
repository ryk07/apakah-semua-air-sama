#!/usr/bin/env python3
"""Entry for make.fun: Apakah semua air sama?

Writes one original single-line answer (at most 140 characters) to
/output/entry.txt. Pure standard library, no network, no reliance on
the working directory: every path is absolute.
"""

import os
from pathlib import Path

LINE = (
    "Tidak — air hujan tawar, air mata asin, air PDAM kadang berasa besi, "
    "jadi yang sama cuma hausnya, bukan airnya."
)

# Why this line: it answers "tidak" straight away, then proves it with
# three concrete waters the reader can taste in their head (rain, tears,
# tap water with its metallic tang), and the punchline flips the premise
# — the only thing all water shares is the thirst, not the water itself.
# The contrast is specific and Indonesian-everyday, not a generic
# "H2O" observation, and the last clause reframes the question.
# The em dash after "Tidak" makes the denial land before the evidence
# arrives, so the joke reads as verdict first, proof second.


def main() -> None:
    line = LINE
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry line is {len(line)} characters, must be 1-140")
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry line must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise ValueError("entry.txt read-back does not match the line")


if __name__ == "__main__":
    main()
