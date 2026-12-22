"""F3, Chapter 12, fig:awt-one-sugar-in-seven. One hundred molecules of sugar, and those that hold at least one rare isotope."""

import random

from _f3_12 import HEAVY, LIGHT, tint
from _f3_12_lab import ALL_COMMON

from chb.figlib import WIDE, figure

RARE = set(random.Random(12).sample(range(100), 15))
assert round(100 * (1 - ALL_COMMON)) == len(RARE)


@figure("f3-12-one-sugar-in-seven", size=(WIDE, 1.5), kind="particles",
        alt="One hundred small pairs of rings in five rows of twenty, each for one molecule of sugar. Fifteen of them, at places taken by lot, are "
            "dark red. The others are pale blue.")
def one_sugar_in_seven(c):
    for k in range(100):
        x, y = 1.0 * (k % 20), -1.0 * (k // 20)
        rare = k in RARE
        colour = HEAVY if rare else LIGHT
        for dx, n in ((-0.2, 6), (0.2, 5)):
            r = 0.21 if n == 6 else 0.19
            c.circle((x + dx, y), r, fill=colour if rare else tint(LIGHT, 0.6), color=colour, width=0.6)
