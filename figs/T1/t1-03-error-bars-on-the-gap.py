"""T1, Chapter 3, Section 6. Three gaps with their bars. Only one is larger than its error. Invented days."""

import math

from _t1 import GREY, MASS, page, words
from _t1_03 import plot

from chb.figlib import FULL, figure

H = 2.5
BAR = 14
DAYS = (("Monday", 8), ("Tuesday", 38), ("Wednesday", -5))
assert round(math.hypot(10, 10)) == BAR and [abs(g) > BAR for _, g in DAYS] == [False, True, False]


@figure("t1-03-error-bars-on-the-gap", size=(FULL, H), kind="graph",
        alt="A graph of the gap in kilograms for three days, with a grey line at zero. Monday: 8, with a bar from minus 6 to 22, which crosses the zero line. Tuesday: 38, with a bar from 24 to 52, far above the zero line. Wednesday: minus 5, with a bar from minus 19 to 9, which crosses it.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.7, 0.95, 9.6, 5.5), (0, 3), (-20, 60), (), (-20, 0, 20, 40, 60), "", "gap in kg", grid=True, ytick=lambda v: f"${v}$")
    c.segment(at(0, 0), at(3, 0), color=GREY, width=1.8)
    for k, (day, gap) in enumerate(DAYS):
        seen = abs(gap) > BAR
        x, y = at(k + 0.5, gap)
        ink = "#B91C1C" if seen else MASS
        lo, hi = at(0, gap - BAR)[1], at(0, gap + BAR)[1]
        c.segment((x, lo), (x, hi), color=ink, width=1.8)
        for v in (lo, hi):
            c.segment((x - 0.17, v), (x + 0.17, v), color=ink, width=1.8)
        c.circle((x, y), 0.13, color=ink, fill=ink)
        words(c, x + 0.35, y, f"${gap}$", pos="right")
        words(c, x, 0.55, day)
    words(c, 9.8, at(0, 38)[1], "a gap that is there", pos="right", colour="#B91C1C")
    words(c, 9.8, at(0, 2)[1], ["these two bars", "cross zero"], pos="right", colour="mutedtext")
