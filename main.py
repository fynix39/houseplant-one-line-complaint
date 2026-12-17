#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to the output directory."""

import os

LINE = (
    "day 7, still no water, three leaves down. "
    "you've watered the fake plant twice. i watched."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
