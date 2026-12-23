"""E1, Chapter 13, fig:cla-up-to. Twenty invented people, each a dot, and the words on the pack."""

import statistics

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, note

from chb.figlib import FULL, figure, tint

LESS = (0, 0, 0, 5, 5, 10, 10, 15, 20, 25, 25, 30, 30, 35, 40, 45, 50, 60, 70, 100)
assert len(LESS) == 20 and statistics.median(LESS) == 25


@figure("e1-13-up-to", size=(FULL, 1.9), kind="graph",
        alt="An axis from 0 to 100 percent less frizz with twenty dots. Most stand between 0 and 50. One stands at 100. A line at 25 percent has ten dots at "
            "or before it and ten at or behind it. An arrow goes from the words up to 100 percent to the last dot.")
def dots(c):
    page(c, FULL, 1.9)
    x0, up, y0 = 0.9, 0.113, 1.35
    c.segment((x0, y0), (x0 + up * 100, y0), width=1.0)
    for p in range(0, 101, 20):
        c.segment((x0 + up * p, y0), (x0 + up * p, y0 - 0.1), width=0.8)
        note(c, x0 + up * p, y0 - 0.35, rf"{p}\,\%", "center")
    seen = {}
    for v in LESS:
        n = seen[v] = seen.get(v, 0) + 1
        colour = FRONT if v == 100 else BACK_SIDE
        c.circle((x0 + up * v, y0 + 0.02 + 0.42 * n - 0.17), 0.17, color=colour, width=0.8, fill=tint(colour, 0.35))
    c.segment((x0 + up * 25, y0 + 1.0), (x0 + up * 25, y0 + 2.35), color=BACK_SIDE, width=1.2, dash="dashed")
    note(c, x0 + up * 25 + 0.15, y0 + 2.15, r"half of the people: 25\,\% or less", colour=BACK_SIDE)
    note(c, x0 + up * 100 + 0.15, y0 + 2.15, r"``up to 100\,\%''", "left", FRONT)
    c.arrow((x0 + up * 100, y0 + 1.85), (x0 + up * 100, y0 + 0.65), color=FRONT, width=1.1)
    note(c, x0 + up * 50, 0.4, "less frizz after four weeks, invented numbers", "center", "mutedtext")
