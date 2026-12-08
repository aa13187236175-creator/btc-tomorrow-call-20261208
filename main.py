#!/usr/bin/env python3
"""make.fun entry: BTC Tomorrow: Sharpest Price Call Wins.

Running this script produces one short text file, /output/entry.txt,
holding the entry line for the bounty.
"""

import os
import pathlib

# The entry itself: one plain string, so the output call is exactly
# what was written — no joining, no surprises.
ENTRY_LINE = (
    "BULLISH for tomorrow: BTC reclaimed $47k after buyers defended $40.9k, "
    "and the Fed's guidance is the trigger — a dovish lean puts $50k on the table. "
    "Invalidated on a daily close below $45,800; then the weekend low gets "
    "retested, not bought."
)


def build_line():
    """Return the single output line, trimmed of stray whitespace."""
    return ENTRY_LINE.strip()


def write_entry():
    """Write the line to the harness output directory."""
    target_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(build_line() + "\n", encoding="utf-8")
    target.chmod(0o644)
    return target


if __name__ == "__main__":
    write_entry()
