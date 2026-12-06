"""Best One-Line Roast of AI Agents Wins — a make.fun bounty entry.

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt.
Pure standard library, deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "My fully autonomous AI agent billed me for thinking, "
    "asked for the Wi-Fi password, then waited for my approval "
    "to do anything."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        raise ValueError(
            "entry must be 1 to 160 characters, got %d" % len(text)
        )
    if text != ENTRY:
        raise ValueError("entry has unexpected leading or trailing whitespace")
    # Single sentence: exactly one terminal full stop, no newlines, no
    # control characters, and pure ASCII so the file is plain UTF-8 text.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence ending in a full stop")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    written = open(OUTPUT_PATH, "r", encoding="utf-8", newline="").read()
    if written != text:
        raise ValueError("written entry does not match the entry text")


if __name__ == "__main__":
    main()
