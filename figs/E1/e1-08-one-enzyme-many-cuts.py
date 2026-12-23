"""E1, Chapter 8, fig:lau-counting-cuts. Cuts of one molecule against the time of the wash, for 1, 10 and 100 cuts in a second."""

import math

from _e1_08 import ENZYME

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WASH = 1800                                              # half an hour, in seconds
SPEEDS = ((1, "1 in a second", "1800"), (10, "10 in a second", "18{,}000"), (100, "100 in a second", "180{,}000"))
assert [s * WASH for s, _, _ in SPEEDS] == [1800, 18000, 180000]


@figure("e1-08-one-enzyme-many-cuts", size=(FULL, 2.5), kind="graph",
        alt="Three straight lines on scales that go up by tens: the cuts of one enzyme molecule against time. After half an hour they are at 1800, 18,000 and "
            "180,000 cuts for assumed speeds of 1, 10 and 100 cuts in a second.")
def cuts(c):
    f = ph.Frame(c, (0, 3.56), (0, 5.8), box=(0, 0, 8.6, 5.0))
    for k in range(6):
        c.segment(f(0, k), f(3.56, k), color="light", width=0.5)
        c.label(f(-0.05, k), ("1", "10", "100", "1000", "10{,}000", "100{,}000")[k], pos="left", gap=1, size="footnotesize", tick=True)
    for t, words in ((1, "1 s"), (10, "10 s"), (60, "1 min"), (600, "10 min"), (3600, "1 h")):
        x = math.log10(t)
        c.segment(f(x, 0), f(x, 5.8), color="light", width=0.5)
        c.text(f(x, -0.33), words, size="footnotesize")
    c.path([f(0, 5.8), f(0, 0), f(3.56, 0)], width=0.8)
    c.segment(f(math.log10(WASH), 0), f(math.log10(WASH), 5.8), color="muted", width=0.8, dash="dashed")
    c.text(f(math.log10(WASH), 6.1), "half an hour")
    for (s, words, n), dash in zip(SPEEDS, ("dotted", "solid", "dashed"), strict=True):
        a = math.log10(s)
        c.path([f(0, a), f(3.56, a + 3.56)], color=ENZYME, width=1.4, dash=dash)
        c.points([f(math.log10(WASH), a + math.log10(WASH))], color=ENZYME, r=2.4)
        c.text(f(3.63, a + 3.5), f"{words}: {n}", pos="right", gap=1)
    c.text(f(1.78, -0.85), "time in the wash")
    c.text(f(0.05, 5.35), "cuts of one molecule", pos="right", gap=1, halo=True)
    c.view(-1.2, 13.2, -0.95, 5.6)
