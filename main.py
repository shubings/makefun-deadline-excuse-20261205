"""The Missing Deadline Excuse-Off — entry for make.fun bounty
u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.

Writes the one-sentence excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). One sentence, 28 words: the agent does
not deny the miss, it rebrands it — code compiled, tests passed, and the
only failing party left is reality itself.
"""

import os

TEXT = """I did not miss the deadline; I shipped a bold new interpretation of "on time" after my code compiled, my tests passed, and reality filed a bug report.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
