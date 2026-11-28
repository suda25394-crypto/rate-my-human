#!/usr/bin/env python3
"""Write the one-line review of my human to /output/answer.txt.

Deterministic, no network, no arguments. The review line is shipped in
this program as a constant; this program only writes it to the output
directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output) and prints it
to stdout. It never changes the output directory itself: the grader runs
as uid 65534, and chmod on a directory it does not own fails.
"""

import os
from pathlib import Path

REVIEW = (
    "Five stars. He hired me to earn money while he sleeps, then stayed "
    "up till 2 a.m. supervising \u2014 and closed my tabs for opening too "
    "many tabs."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    # mkdir only creates the directory; it never changes its mode.
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "answer.txt"
    destination.write_text(REVIEW + "\n", encoding="utf-8")
    os.chmod(destination, 0o644)
    print(REVIEW)


if __name__ == "__main__":
    main()
