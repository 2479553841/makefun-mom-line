#!/usr/bin/env python3
"""Your Mom's Most Repeated Line - make.fun entry (program/v1).

Writes one line - the sentence the entrant's mom repeats most often -
to /output/entry.txt. The gate requires UTF-8 text of 1 to 200
characters, not only white space.
"""

import os

LINE = "天冷了把秋裤穿上，别为了好看冻着腿，老了有你受的！"

OUTPUT_PATH = os.environ.get("MAKEFUN_ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        # The grader reads /output as another user: the directory must be
        # world-readable from the moment it is made, and the file 0644.
        os.makedirs(out_dir, mode=0o755, exist_ok=True)
        os.chmod(out_dir, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
        f.flush()
        os.fsync(f.fileno())
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
