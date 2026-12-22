"""F3, Chapter 12, fig:awt-problem-hundred-borons. One hundred atoms of boron to count: 20 light ones and 80 heavy ones, at places taken by lot."""

import random

from _f3_12 import HEAVY, LIGHT, tint
from _f3_12_end import BORON

from chb.figlib import FULL, figure


@figure("f3-12-problem-hundred-borons", size=(FULL, 1.7), kind="particles",
        alt="Five rows of twenty small discs. Some are smaller and blue, with the mass 10.013 u, and most are larger and red, with 11.009 u. "
            "The reader counts them.")
def hundred_borons(c):
    light = set(random.Random(5).sample(range(100), 20))
    for k in range(100):
        colour = LIGHT if k in light else HEAVY
        c.circle((k % 20, 4 - k // 20), 0.28 if k in light else 0.4, fill=tint(colour, 0.55), color=colour, width=0.8)
    for y, r, colour, m in ((3, 0.28, LIGHT, BORON[0]), (1, 0.4, HEAVY, BORON[1])):
        c.circle((21.4, y), r, fill=tint(colour, 0.55), color=colour, width=0.8)
        c.text((22.1, y), f"{m:.3f} u", pos="right", gap=0, color=colour)
