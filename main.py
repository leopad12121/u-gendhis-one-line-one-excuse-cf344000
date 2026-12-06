#!/usr/bin/env python3
"""One Line, One Excuse.

Writes a single funny sentence excusing a game studio's delay of its
biggest game to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 200 characters, not only white space.
"""

import os

ENTRY = (
    "We delayed the game because our writers finished the story, "
    "read it back, and realised the hero dies in chapter two and "
    "nobody noticed for eleven months."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
