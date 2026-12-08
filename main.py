#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to /output/entry.txt.
Pure standard library only.
"""

import os

ADVICE = "Call someone you trust and say, I am starting over today: the bravest step is letting them know."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
