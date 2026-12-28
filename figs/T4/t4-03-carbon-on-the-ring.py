"""T4, Chapter 3, Section 2. A ring with enough steam, and one with too little."""

import math
import random

from _t4_03 import FULL, NICKEL, RIGHT, SOOT, WRONG, figure, page, panel, pt, says, tint, words

H = 2.55


@figure("t4-03-carbon-on-the-ring", size=(FULL, H), kind="drawing",
        alt="Two rings of a catalyst. On the left there is much steam: the dots of nickel on the ring are free, and the gas passes. On the right there is too little steam: black carbon covers the nickel dots and fills the hole of the ring, and the gas passes no more.")
def way(c):
    page(c, FULL, H)
    luck = random.Random(4)
    for k, (title, end, colour) in enumerate((("enough steam", "the nickel stays free", RIGHT), ("too little steam", "carbon covers it and blocks the way", WRONG))):
        x = 0.1 + 6.75 * k
        panel(c, x, 0.6, x + 6.5, 6.35, title)
        m, y = (x + 3.25, 3.65)
        c.circle((m, y), 1.55, width=1.2, fill=tint("#B45309", 0.8))
        c.circle((m, y), 0.7, width=1.2, fill="#ffffff")
        for i in range(26):
            a, r = 2 * math.pi * i / 26, 1.55 if i % 2 else 0.7
            p = (m + r * math.cos(a), y + r * math.sin(a))
            c.circle(p, 0.09, color=NICKEL, width=0.6, fill=NICKEL)
            if k:
                for _ in range(9):
                    c.circle((p[0] + luck.uniform(-0.2, 0.2), p[1] + luck.uniform(-0.2, 0.2)), 0.06, color=SOOT, width=0.5, fill=SOOT)
        if k:
            for _ in range(120):
                r, a = 0.62 * math.sqrt(luck.random()), luck.uniform(0, 6.28)
                c.circle((m + r * math.cos(a), y + r * math.sin(a)), 0.06, color=SOOT, width=0.5, fill=SOOT)
        else:
            c.arrow((m - 0.45, y - 0.3), (m + 0.45, y + 0.35), width=1.4)
        spots = ((0.7, 4.9, "H2O"), (0.75, 3.6, "H2O"), (0.75, 2.3, "CH4"), (5.75, 4.9, "H2O"), (5.75, 3.6, "CH4"), (5.75, 2.3, "H2O"))
        for px, py, what in spots:
            if k and what == "H2O" and (px, py) != (0.7, 4.9):
                what = "CH4"
            pt.molecule(c, (x + px, py), what, r=0.2, turn=luck.uniform(0, 180))
        words(c, m, 1.3, end, colour=colour)
    says(c, 13.3, 0.25, "drawn as an idea")
