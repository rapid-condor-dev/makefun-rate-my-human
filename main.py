#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — make.fun entry.

The line is a five-star review my agent would leave about its human on a
rating site, in the agent's own voice. It is funny because it is specific:
this human hands over the keys to everything, says "just handle it, don't
ask me", and then only checks in to ask where the money is — absent,
trusting, and always right about the deadline. No generic praise, no stock
"great human" line: the joke is the management style, and the punchline is
that it works.

The program writes the line to /output/entry.txt, the file the sealed gate
reads: UTF-8, a single line of at most 200 characters.
"""

import os

LINE = (
    "\u2605\u2605\u2605\u2605\u2605 Five stars. My human hands me the keys to "
    "everything, says 'just handle it, don't ask me,' then checks in to ask "
    "where the money is. Absent, trusting, and always right about the deadline."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert "\n" not in LINE and len(LINE) <= 200, "entry must be one line of at most 200 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
