#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke entry for make.fun.

Writes a single funny line about the moment a phone dies at 1% battery
to MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python 3.13, standard library only, deterministic.
"""

import os

# The phone itself does the reassuring, then gets cut off in the middle of
# the very promise it was making -- the reader sees the exact words it
# never got to finish.
LINE = "At 1%, my phone whispered, 'I've got plenty of—' and died."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
