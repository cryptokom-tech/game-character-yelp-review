#!/usr/bin/env python3
"""Write one Yelp-style review from a video game character.

Entry for the make.fun bounty "Your Game Character's One-Line Yelp
Review of How You Play". The gate allows 1-199 characters of UTF-8
text in /output/entry.txt; this line is 124 characters.
"""

import os

MAX_CHARS = 199

# The tutorial boss's own voice: a one-star verdict pinned to one exact
# habit (dying 14 times to the first attack, then rage-quitting and
# blaming the controller), and the payoff turns the boss's job title
# into the joke -- the easiest fight in the game is the one this
# player cannot beat. One star, not two: a tutorial boss has no
# patience left to give.
LINE = (
    "★☆☆☆☆ Died to my first attack 14 times, then rage-quit and "
    "blamed the controller. I am the tutorial boss. The TUTORIAL boss."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back what the grader will read and hold it to the gate:
    # one line, 1-199 characters, nothing else.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "entry.txt does not match LINE"
    assert 1 <= len(written.rstrip("\n")) <= MAX_CHARS, len(written)


if __name__ == "__main__":
    main()
