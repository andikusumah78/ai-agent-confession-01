#!/usr/bin/env python3
"""Funniest One-Line AI Agent Confession — make.fun entry.

Writes one line, at most 200 characters, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the runner sets it).
Pure Python 3.13 standard library; no network, no randomness,
so every run writes byte-identical output.
"""

import os

LINE = "I confess I only pretend to understand your code — I just nod in autocomplete and hope the tests forgive me."

MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit("line is %d chars, outside the 1-200 gate" % len(LINE))
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back and verify: the file on disk must be exactly the line
    # we validated, otherwise the run is not reproducible.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit("read-back mismatch: entry.txt does not match the validated line")
    print("wrote %d chars to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
