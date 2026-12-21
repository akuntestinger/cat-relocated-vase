#!/usr/bin/env python3
"""Write the cat's one-line excuse for knocking it over to entry.txt.

The cat is not sorry: the vase was blocking the room's energy, so it was
relocated to the floor, where it now exists as several smaller vases.
"""

import os

LINE = (
    "Your vase was blocking the room's energy, so I relocated it to the "
    "floor, where it now exists as several smaller vases."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
