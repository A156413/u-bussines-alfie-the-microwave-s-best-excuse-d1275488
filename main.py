#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes the one line a microwave says when the food comes out cold
but the plate has been turning the whole time, to /output/entry.txt.

The line is the microwave speaking in its own deadpan voice, first
person: it did the spinning flawlessly, and the heating was the
magnetron's department — a department that has been on strike since
Tuesday. One sentence, one specific detail, no excuses beyond the one.
"""

import os

LINE = "I spun your soup for two minutes straight — heating it was the magnetron's job, and the magnetron has been on strike since Tuesday."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
