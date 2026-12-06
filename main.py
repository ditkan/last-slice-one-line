#!/usr/bin/env python3
"""Last Slice, One Line — entry program.

Writes one line, in the voice of the last slice of pizza left in the
box that nobody took, to <OUTPUT_DIR>/entry.txt.

The line: the slice is the spare tire of dinner — the one slice nobody
reaches for, riding in the trunk of the box, waiting for a 2 a.m.
breakdown that would finally make it wanted.
"""

import hashlib
import os
import sys

LINE = (
    "I'm the spare tire of dinner \u2014 seven slices got eaten, "
    "and I'm still in the trunk of this box waiting for a 2 a.m. breakdown."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")


def verify(path: str) -> str:
    """Re-read what was written and confirm it round-trips as one line."""
    raw = open(path, "rb").read()
    text = raw.decode("utf-8")  # raises on non-UTF-8 bytes
    stripped = text.strip("\n")
    if stripped != LINE:
        raise ValueError("round-trip mismatch: file content differs from LINE")
    if text.count("\n") > 1 or "\r" in text:
        raise ValueError("round-trip mismatch: file is not a single line")
    return text


def main() -> int:
    validate(LINE)
    if "--dry-run" in sys.argv:
        print("dry-run: entry valid, nothing written")
        print(f"entry: {LINE}")
        print(f"chars: {len(LINE)} (cap {MAX_CHARS}), words: {len(LINE.split())}")
        return 0
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    verify(path)
    digest = hashlib.sha256(payload).hexdigest()
    print(f"wrote {path}")
    print(f"chars: {len(LINE)} (cap {MAX_CHARS}), bytes: {len(payload)}")
    print(f"words: {len(LINE.split())}, sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
