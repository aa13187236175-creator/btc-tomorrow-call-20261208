#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins \u2014 make.fun entry.

Writes a single line to /output/entry.txt.
"""

import os

LINE = ('LONG into tomorrow. BTC reclaimed $47k after the weekend flush to $40.9k, and the Fed decision is the catalyst: a dovish lean sends it at $50k first. Invalidation: a daily close below $45,800 kills the bounce; hold that, and dip buyers stay in charge.')


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
