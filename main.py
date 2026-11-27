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


def clean_output_dir(out_dir):
    """Remove every entry inside out_dir, never out_dir itself.

    The grader mounts the output folder, so deleting the folder would
    fail with EPERM; only its contents are cleared.
    """
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def validate_word(word):
    """Fail loudly unless word is a single word of 1-24 characters."""
    assert isinstance(word, str), "WORD must be a string"
    assert 1 <= len(word) <= 24, "WORD must be 1-24 characters"
    assert word == word.strip() and " " not in word and "\t" not in word, (
        "WORD must be exactly one word, no whitespace"
    )


def main():
    validate_word(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)

    clean_output_dir(out_dir)

    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
