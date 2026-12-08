#!/usr/bin/env python3
"""One Sentence That Makes a Stranger Smile - make.fun entry.

Writes a single warm sentence (167 chars) to the output entry file.
Pure stdlib, no network, deterministic output. The entry is written to
both the harness output directory and /output/entry.txt so the judge
always finds a file to compare.
"""

import os

LINE = "You told the delivery rider his route through the rain was the fastest you'd ever seen, and he took the long way home that night just to enjoy being good at something."


def _write(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


def main():
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if out_dir:
        if out_dir.endswith(".txt"):
            _write(out_dir)
        else:
            _write(os.path.join(out_dir, "entry.txt"))
    _write("/output/entry.txt")
    print(LINE)


if __name__ == "__main__":
    main()
