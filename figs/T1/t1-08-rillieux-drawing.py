"""T1, Chapter 8, Section 6. Open kettles over a fire, and closed pans in a row. Drawn new from the idea, without people."""

import math

from _t1 import ENERGY, SUGAR, arrow, page, tint, words
from _t1_08 import MASS, flame, pan, steam

from chb.figlib import FULL, figure

H = 3.4


@figure("t1-08-rillieux-drawing", size=(FULL, H), kind="story",
        alt="At the top four open kettles with juice stand in a row over one long fire, and steam goes up from each one into the sky. Below, three closed pans stand in a row. Fresh steam goes into the jacket of the first one only. A pipe leads the steam of the first pan into the jacket of the second one, and that of the second pan into the jacket of the third one.")
def way(c):
    page(c, FULL, H)
    words(c, 0.15, 8.25, "before: open kettles in a row", pos="right")
    for k in range(4):
        x, y, r = 2.4 + 2.5 * k, 6.75, 0.95 - 0.09 * k
        bowl = [(x + r * math.cos(math.pi + math.pi * i / 24), y + 0.85 * r * math.sin(math.pi + math.pi * i / 24)) for i in range(25)]
        c.path(bowl, closed=True, width=1.3, fill=tint(SUGAR, 0.6))
        steam(c, x, y + 0.12, 0.95, n=3, gap=0.34)
        for d in (-0.3, 0.25):
            flame(c, x + d, 5.05, 0.55)
    c.path([(1.0, 4.98), (11.2, 4.98)], width=1.6)
    c.path([(0.85, 6.75), (0.85, 4.98)], width=1.6)
    c.path([(11.2, 6.75), (11.2, 4.98)], width=1.6)
    words(c, 12.35, 5.45, "one fire", colour="#D9480F")
    words(c, 12.35, 7.3, ["steam into", "the sky"], colour="mutedtext")
    words(c, 0.15, 4.35, "after: closed pans in a row", pos="right")
    xs = (2.3, 5.6, 8.9)
    tops = [pan(c, x, 0.65, 2.1, 1.95, level=0.5) for x in xs]
    arrow(c, [(0.5, 0.85), (xs[0], 0.85)], "mass", ENERGY, width=1.6)
    words(c, 1.15, 1.4, ["fresh", "steam"], colour=ENERGY)
    for a, x in zip(tops, xs[1:]):
        t = a["top"]
        c.path([(t[0], t[1] - 0.05), (t[0], 3.75), (x - 0.55, 3.75), (x - 0.55, 0.85), (x, 0.85)], color=MASS, width=1.6, arrow="->")
    t = tops[-1]["top"]
    arrow(c, [(t[0], t[1] - 0.05), (t[0], 3.75), (12.0, 3.75)], "mass", MASS, width=1.6)
    words(c, 12.3, 3.25, "to a pump")
