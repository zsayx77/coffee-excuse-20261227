"""One-line excuse a coffee machine gives for being slow on Monday.

Writes the line to /output/entry.txt (UTF-8, 1-160 characters).
Falls back to ./output/entry.txt when /output is not writable,
so the program can be tested locally.
"""

import os

LINE = (
    "Sorry I'm slow — I'm brewing at the speed of the beans' Monday "
    "morning commute: they left the hopper late and the traffic "
    "inside my grinder is brutal."
)


def main() -> None:
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
