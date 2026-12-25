"""P7, Chapter 12, fig:pou-soils-of-the-report. Sixteen pipes: computed against weighed."""

import math

from _p7 import page
from _p7_12 import MARK, OXIDIZED, SITES, pipes, say, tint
from _p7_05 import graph

from chb.figlib import BACK, FULL, figure

ALL = pipes()
assert len(ALL) == 16 and round(sum(v[1] / v[2] for v in ALL.values()) / 16, 1) == 1.3


def lg(v):
    return math.log10(v)


@figure("p7-12-soils-of-the-report", size=(FULL, 3.4), kind="graph",
        alt="Sixteen points on two scales of powers of ten from 2 to 200 grams, computed along the bottom and weighed up the side, with a line of equality and a band of a factor of 1.5. Most "
            "points lie on or below the line, inside the band or a little under it. The pipes of Sardis are at the lower left, those of Berwick at the upper right.")
def soils(c):
    page(c, FULL, 3.4)
    t = (2, 5, 10, 20, 50, 100, 200)
    a, b = lg(2), lg(200)
    f = graph(c, (a, b), (a, b), (1.6, 1.2, 8.6, 7.5), [lg(v) for v in t], [lg(v) for v in t], "computed from the current, g", "weighed, g", xl=[str(v) for v in t], yl=[str(v) for v in t], down=0.72)
    w = lg(1.5)
    c.path([f(a, a), f(a, a + w), f(b - w, b), f(b, b), f(b, b - w), f(a + w, a)], closed=True, color=None, fill=tint("#6B7280", 0.8), layer=BACK)
    c.segment(f(a, a), f(b, b), width=1.0)

    def mark(p, site):
        if site in "FE":
            c.circle(p, 0.12, color=OXIDIZED, width=1.2, fill=OXIDIZED if site == "F" else "white", layer=MARK)
        else:
            x, y = p
            c.path([(x - 0.11, y - 0.11), (x + 0.11, y - 0.11), (x + 0.11, y + 0.11), (x - 0.11, y + 0.11)], closed=True, color=OXIDIZED, width=1.2, fill=OXIDIZED if site == "D" else "white", layer=MARK)
    for name, (_, x, y) in ALL.items():
        mark(f(lg(x), lg(y)), name[0])
    for k, site in enumerate("FEDC"):
        mark((9.4, 6.6 - 0.75 * k), site)
        say(c, (9.6, 6.6 - 0.75 * k), SITES[site], pos="right", gap=3)
    c.segment((9.15, 3.4), (9.65, 3.4), width=1.0)
    say(c, (9.65, 3.4), "both agree", pos="right", gap=3)
    c.path([(9.15, 2.5), (9.65, 2.5), (9.65, 2.8), (9.15, 2.8)], closed=True, color=None, fill=tint("#6B7280", 0.8))
    say(c, (9.65, 2.65), "a factor of 1.5", pos="right", gap=3)
