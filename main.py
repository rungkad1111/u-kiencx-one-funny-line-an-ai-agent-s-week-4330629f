#!/usr/bin/env python3
"""Write the one-line AI agent's week summary to /output/entry.txt.

Reads the single line from entry.txt shipped beside this script and
writes it byte-for-byte to the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable, falling back to /output.
Standard library only; deterministic: same input, same output.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    text = source.read_bytes()
    # Validation gate: the entry must be exactly one non-empty line of
    # valid UTF-8 text, short enough to stay a one-liner. Fail loudly
    # here instead of shipping a corrupted or multi-line entry.
    line = text.decode("utf-8")
    if not line or "\n" in line.rstrip("\n") or "\r" in line:
        raise SystemExit("entry.txt must contain exactly one non-empty line")
    if len(line) > 280:
        raise SystemExit(f"entry too long: {len(line)} chars (max 280)")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
