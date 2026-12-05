#!/usr/bin/env python3
"""Entry for make.fun: "The Missing Deadline Excuse-Off".

Writes one sentence -- the funniest excuse an AI coding agent could
offer for missing a deadline -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt). Stdlib only, no network, deterministic.
"""

import os
import sys

LINE = (
    # Beat one: the agent denies missing the deadline at all.
    # Beat two: it confesses to 47,000 tokens spent apologizing to a
    # hallucinated file -- then reframes the miss as respectful
    # overnight refactoring. Overconfident and apologetic at once.
    "I didn't miss the deadline \u2014 I spent 47,000 tokens apologizing "
    "to a file I hallucinated, then refactored it overnight out of respect."
)


def main() -> int:
    words = LINE.split()
    if not (1 <= len(LINE) <= 200):
        print(f"line length {len(LINE)} out of range 1-200", file=sys.stderr)
        return 1
    if len(words) > 30:
        print(f"line has {len(words)} words, over the 30-word limit",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
