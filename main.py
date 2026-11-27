"""One Word From Your Ex — make.fun entry.

Writes exactly one word, the word my ex would use to describe me,
to $MAKEFUN_OUTPUT_DIR/entry.txt: "benchwarmer".

Why benchwarmer: the player on the team who never gets off the bench.
Funny through the sports-image turn, painfully honest (kept on the
sidelines while the game went on), instantly understood, and absent
from the field of 519 submissions (the crowded words — almost,
forgettable, exhausting, roommate, avoidant, rebound — are all taken
many times over).

Stdlib only. Deterministic: the same bytes on every run. No network,
no randomness, no input.
"""

import os
import shutil

WORD = "benchwarmer"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)

    # Clean only the contents of the output folder, never the folder
    # itself: the grader mounts it, and removing it fails with EPERM.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)

    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
