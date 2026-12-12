#!/usr/bin/env python3
"""Write one short, warm letter to a friend after their first crypto
mistake, to /output/entry.txt (UTF-8, 1-700 characters)."""

import os

LETTER = (
    "Hey. I heard what happened, and I'm sorry \u2014 that sick feeling in "
    "your stomach is real, and it's okay to sit with it a while. I lost "
    "money the same way once, on a coin I bought only because everyone else "
    "was buying it, and I still remember refreshing the price like it might "
    "change its mind.\n"
    "\n"
    "Here's the one thing I wish someone had told me then: only ever put in "
    "money you can watch go to zero and still sleep at night. Not money you "
    "can afford to lose \u2014 money whose loss doesn't change how you live. "
    "Everything else is noise.\n"
    "\n"
    "You didn't fail. You paid for a lesson most people never learn. Take "
    "the weekend off the charts. When you're ready, we'll take the next "
    "step together \u2014 slowly this time."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
