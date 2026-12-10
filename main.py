"""One-line joke entry for the make.fun Phone Dies at 1% bounty.

Writes a single funny line about the moment a phone dies at 1% battery
to MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

JOKE = "At 1%, my phone calmly said 'don't panic' — then died mid-sentence."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(path)


if __name__ == "__main__":
    main()
