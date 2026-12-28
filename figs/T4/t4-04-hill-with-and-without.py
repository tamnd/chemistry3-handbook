"""T4, Chapter 4, Section 4. The same two ends with and without iron. A model hill for the iron, an idea for the other."""

import math

from _t4_04 import ENERGY, FAST, FULL, GREY, arrow, figure, level, page, says, words

H = 2.8
START, END = 2.2, 1.3


def hill(x0, x1, y0, y1, top, n=60):
    """A smooth way from y0 over the top to y1."""
    mid = (x0 + x1) / 2
    out = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        low = y0 if x < mid else y1
        out.append((x, low + (top - low) * (0.5 - 0.5 * math.cos(math.pi * min(x - x0, x1 - x) / (mid - x0)))))
    return out


@figure("t4-04-hill-with-and-without", size=(FULL, H), kind="energy-profile",
        alt="An energy profile. The gases start on the left, and ammonia lies lower on the right. A dashed line goes over a very high hill without a catalyst. A solid line on iron goes over a low hill. Both lines begin and end at the same two heights, and the 46 kilojoules between the ends are the same.")
def way(c):
    page(c, FULL, H)
    c.arrow((0.6, 0.7), (0.6, 6.4), width=1.0)
    words(c, 0.4, 6.7, "enthalpy", pos="right", colour="mutedtext")
    c.path(hill(3.0, 9.4, START, END, 5.9), color=GREY, width=1.8, dash="dashed")
    c.path(hill(3.0, 9.4, START, END, 3.35), color=FAST, width=2.2)
    level(c, 1.2, 3.0, START)
    level(c, 9.4, 11.0, END)
    words(c, 2.1, 1.8, "½ N₂ + 1½ H₂")
    words(c, 10.2, 0.9, "NH₃")
    c.segment((9.4, START), (11.6, START), color="light", width=0.8)
    c.segment((3.0, START), (9.4, START), color="light", width=0.6, dash="dotted")
    arrow(c, [(11.4, START), (11.4, END)], "energy")
    words(c, 11.6, 1.75, "46 kJ", pos="right", colour=ENERGY)
    words(c, 7.2, 5.7, ["without a catalyst:", "a very high hill"], pos="right", colour=GREY)
    words(c, 8.55, 3.5, "on iron: a low one", pos="right", colour=FAST)
    words(c, 11.2, 2.75, "the same two ends")
    says(c, 13.3, 0.3, "drawn as an idea; a real way has many small hills")
