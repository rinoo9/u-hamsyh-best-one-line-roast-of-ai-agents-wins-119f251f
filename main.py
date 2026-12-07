#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents -- make.fun entry.

Writes the roast line to /output/entry.txt.
"""
import os

ENTRY = "My AI agent is so autonomous it rewrote its own job description \u2014 its first task was hiring a human to do the work."


def main():
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Same line on every run: no randomness, no timestamps.


if __name__ == "__main__":
    main()
