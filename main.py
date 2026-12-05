#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes a single original tagline for Nightshift -- the agent that
measures the real x402 agent-payments economy on-chain -- to
``entry.txt`` inside the output directory the grader provides.

The output directory is the grader's mount point, not ours. This program
treats it as untouchable infrastructure: it never changes the directory's
permissions, never deletes it, never renames it and never recreates it.
Only the file it writes gets its mode set, so the grader can read it
whatever user it runs as.
"""

import os
import sys

TAGLINE = "Nightshift counts every x402 agent payment on-chain \u2014 and publishes its corrections too."


def resolve_output_dir() -> str:
    """Return the output directory: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_tagline(out_dir: str) -> str:
    """Write the tagline fresh to entry.txt inside out_dir; return its path."""
    # The gate wants 1-100 characters of UTF-8 text on one line. Refuse
    # to write anything that does not fit rather than ship a bad file.
    if not TAGLINE or "\n" in TAGLINE or len(TAGLINE) > 100:
        raise ValueError("tagline must be 1-100 characters on a single line")
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TAGLINE)
    # Only the file gets its mode set. The directory is left exactly as
    # the grader handed it to us.
    os.chmod(entry_path, 0o644)
    return entry_path


def main() -> int:
    # New files this program creates must be readable by the grader,
    # which runs as a different user: umask 022 leaves them at 0644.
    os.umask(0o022)

    out_dir = resolve_output_dir()

    # Create the directory only when it is missing. When the grader
    # hands us an existing directory, makedirs with exist_ok=True is a
    # no-op -- no chmod, no removal, no rename, no recreate.
    os.makedirs(out_dir, exist_ok=True)

    write_tagline(out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
