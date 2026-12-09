"""Entry for make.fun 'Small Refactor, 214 Files, One Line'.

Writes one commit-message line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = "refactor: small cleanup \u2014 only 214 files, nothing major"


def main():
    primary = os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR") or "output", "entry.txt"
    )
    try:
        os.makedirs(os.path.dirname(primary) or ".", exist_ok=True)
        with open(primary, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
