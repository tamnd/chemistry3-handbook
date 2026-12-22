"""F2, Chapter 4, fig:wei-water-climbs. Water at a wall of clean glass and at a wall of wax, with its molecules."""

import math
import random

from _f2_04 import SOLID, STEEL, WATER, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f2-04-water-climbs-glass", size=(FULL, 2.4), panels=2, cols=2, kind="particles",
        alt="Water molecules at a wall. A: at a wall of clean glass the surface climbs and the molecules sit close along the glass. "
            "B: at a wall of wax the surface bends down, and the molecules keep away from the wall.")
def water_climbs(a, b):
    for c, side, words, wall, cap in ((a, 1, "glass", STEEL, "clean glass: up"), (b, -1, "wax", SOLID, "wax: down")):
        c.view(-1.6, 11, 0, 7.6)
        c.polygon([(-1.5, 0), (0, 0), (0, 7.5), (-1.5, 7.5)], fill=tint(wall, 0.72), width=0.9)
        c.text((-0.75, 6.9), words, gap=0)

        def top(x, side=side):
            return (3.4 + 3.4 * math.exp(-x / 1.9)) if side > 0 else 4.4 - 2.4 * math.exp(-x / 1.5)
        xs = [11 * i / 60 for i in range(61)]
        c.path([(0, 0), *[(x, top(x)) for x in xs], (11, 0)], closed=True, color=None, fill=tint(WATER, 0.86))
        c.path([(x, top(x)) for x in xs], color=WATER, width=0.8, dash="dashed")
        r = random.Random(4)
        first = 0.42 if side > 0 else 0.78
        row, y = 0, 0.45
        while y < 7:
            x = first + (0.5 if row % 2 else 0)
            while x < 10.7:
                if y < top(x) - 0.2:
                    ch.molecule(c, (x + r.uniform(-0.07, 0.07), y + r.uniform(-0.07, 0.07)), "H2O", r=0.36, turn=r.uniform(0, 360), show="none")
                x += 1.0
            y += 0.86
            row += 1
        c.caption = cap
