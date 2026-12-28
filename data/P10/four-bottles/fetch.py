"""Make the invented data set four-bottles and check its numbers.

Nobody measured the counts. They come from shares that we chose, from the half-life of lanthanum-140 and from a chance with a fixed seed, so this program is the source of the set. It uses no network.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/counts.csv
  python3 -I fetch.py --check   compare the extract with the program
"""

import math
import os
import random
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract", "counts.csv")
HALF_LIFE_DAYS = 1.67858  # lanthanum-140, Live Chart of Nuclides, read 2026-12-28
START = 10000  # counts per minute at time zero, invented
SHARES = ((90, 1, 2, 3), (58, 31, 4, 3), (47, 40, 6, 3), (42, 43, 8, 3))  # percent in water, wall, filter, pipette; 4 are always missing
MINUTES = 2  # how long each part was counted


def rows():
    """One row for each bottle: day and the four counts per minute."""
    chance = random.Random(140)
    table = []
    for day, shares in enumerate(SHARES):
        left = 2 ** (-day / HALF_LIFE_DAYS)
        table.append((day, *(round(chance.gauss(START * s / 100 * left, math.sqrt(START * s / 100 * left / MINUTES))) for s in shares)))
    return table


def text():
    """The whole file."""
    lines = ["# INVENTED counts, computed in fetch.py from shares that we chose. Nobody measured them.", "day,water_per_min,bottle_per_min,filter_per_min,pipette_per_min"]
    lines += [",".join(str(x) for x in row) for row in rows()]
    return "\n".join(lines) + "\n"


def main():
    """Print, write or check."""
    if "--write" in sys.argv:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text())
    elif "--check" in sys.argv:
        with open(OUT, encoding="utf-8") as f:
            if f.read() != text():
                sys.exit("extract/counts.csv is not what the program makes")
        print("good: the extract is what the program makes")
    else:
        print(text(), end="")


if __name__ == "__main__":
    main()
