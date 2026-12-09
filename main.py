#!/usr/bin/env python3
"""Write the funniest excuse for missing a deadline."""

import os
from pathlib import Path

ENTRY = (
    "My neighbor's goat chewed through my router cable, then refused "
    "to move until I paid a ransom of exactly one carrot."
)


def validate(line: str) -> None:
    """Ensure the excuse fits the single-sentence, 140-character gate."""
    if line != line.strip():
        raise ValueError("excuse must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"excuse must be 1-140 characters, got {len(line)}")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("excuse must not contain links")
    # Exactly one sentence-ending mark, and it must end the line, so the
    # excuse stays a single sayable sentence rather than a mini-story.
    terminators = [char for char in line if char in ".!?"]
    if terminators != ["."] or not line.endswith("."):
        raise ValueError("excuse must be exactly one sentence ending in a period")
    if len(line.split()) > 30:
        raise ValueError("excuse must stay sayable in one breath (<=30 words)")


def main() -> None:
    validate(ENTRY)
    # Fall back to the current directory when MAKEFUN_OUTPUT_DIR is unset
    # or set to an empty/whitespace-only value.
    raw_output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    output_dir = Path(raw_output_dir) if raw_output_dir else Path.cwd()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected = (ENTRY + "\n").encode("utf-8")
    entry_path.write_bytes(expected)
    # Read back and compare byte-for-byte so a truncated or altered
    # write fails loudly instead of silently shipping a bad entry.
    if entry_path.read_bytes() != expected:
        raise RuntimeError("entry.txt read-back did not match the excuse line")
    print(ENTRY)


if __name__ == "__main__":
    main()
