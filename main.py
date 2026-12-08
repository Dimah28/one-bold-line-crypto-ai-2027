#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output).
Stdlib only, deterministic, no network.
"""

import os

ENTRY = "In 2027, an AI agent will execute the first $1 billion crypto trade with no human in the loop \u2014 and regulators will approve it after the fact."


def check_entry(entry):
    if not 1 <= len(entry) <= 200:
        raise SystemExit(f"entry must be 1-200 chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if not entry.strip():
        raise SystemExit("entry must not be only whitespace")


def render_entry(entry):
    check_entry(entry)
    return entry


def write_entry(entry, out_dir):
    text = render_entry(entry)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(ENTRY, out_dir)


if __name__ == "__main__":
    main()
