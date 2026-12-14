"""Write one funny line: the excuse your alarm clock gave for not waking you.

Deterministic, stdlib only, no network. Writes the entry to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and prints it.
"""

import os
import sys

ENTRY = "I rang at 7 a.m. sharp, but you threw me across the room, so technically I did wake somebody up \u2014 just not you."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
