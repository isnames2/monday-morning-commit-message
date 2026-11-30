#!/usr/bin/env python3
"""Write the Monday Morning Commit Message entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure Python standard library. Deterministic: the same bytes on every run,
no trailing newline.
"""

import os

ENTRY = "fix(prod): Monday's outage was Friday's 5pm deploy, which took the weekend off and showed up broken at 9am"
# One sentence, 1-200 chars, in the voice of a git commit message:
# Friday's 5pm deploy is the culprit, and it behaved like the rest of us.


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
