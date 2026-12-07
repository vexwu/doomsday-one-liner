#!/usr/bin/env python3
"""Doomsday one-liner for make.fun's "The End Is Nigh" bounty.

The program writes exactly one line to /output/entry.txt (the text
the judge reads) and also prints it: the predicted end-of-the-world
day, followed by a short funny reason tied to that day.
2 November 2031 is the Sunday the clocks go back in the US
(daylight saving ends), so the joke fits the date.
Gate: /output/entry.txt must be UTF-8 text of 1-200 characters.
"""

import os

LINE = (
    "2 November 2031 \u2014 the clocks go back, so the world ends an hour "
    "late and nobody can agree whether doomsday gained an hour or lost one."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
