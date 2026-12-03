#!/usr/bin/env python3
"""Last Words at One Percent.

Writes the single dying line of a phone battery at 1% to
$MAKEFUN_OUTPUT_DIR/entry.txt (one line, plain UTF-8 text).

The line: a battery that clung to its last percent for an hour,
only to watch its owner spend that final breath on a raccoon
stealing a sandwich. Petty, specific, painfully true.

Deterministic by design: no randomness, no clock, no network,
no input files — every run writes the exact same bytes.
"""

import os

ENTRY = "I clung to 1% for an hour, and you spent my last breath watching a raccoon steal a sandwich."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
