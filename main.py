#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single line -- the dog's Yelp-style review of its owner --
to <output dir>/entry.txt. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable and defaults to /output.

Python standard library only, no network access, deterministic.
"""

import os
import sys

LINE = (
    "4/5: Management cries into my neck at 2am, then bribes me with "
    "the warm couch spot and one stolen fry. No boundaries, flawless "
    "left-ear scratches. Renewed for life, against my judgment."
)

MAX_CHARS = 199


def validate(line: str) -> None:
    """Check the entry line against the competition gate."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, path)
    # The grader may read entry.txt as a different user, so make the
    # output world-readable regardless of the process umask.
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: entry.txt on disk does not match the validated line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
