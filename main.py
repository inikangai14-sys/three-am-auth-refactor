#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit-message sentence to /output/entry.txt (or the
directory named by MAKEFUN_OUTPUT_DIR). Standard library only.
"""
import os

TEXT = (
    "Refactored auth.py at 3 a.m. because it looked lonely, "
    "and now login works exactly twice before forgetting who you are."
)


def main() -> None:
    if not (1 <= len(TEXT) <= 160):
        raise SystemExit(f"entry must be 1-160 chars, got {len(TEXT)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the entry sits at the character limit's
    # discipline and the gate counts every byte.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
