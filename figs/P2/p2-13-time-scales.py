"""P2, Chapter 13, fig:sea-time-scales. How long the steps between the gas and the shell take, from a second to a million years.

19 s: johnson1982, one half of the carbon dioxide at 25 degrees. The years: ciais2013, box 6.1 and FAQ 6.2.
"""

import math

from _p2_13 import ACID, BICARB, GAS, MARK, SHELL, WATER, tint

from chb.figlib import BACK, FULL, figure

YEAR = 365.25 * 24 * 3600
LO, HI, WIDE = -0.5, 14.0, 13.6
ROWS = (("one half of the gas reacts with water", 19, None, GAS),
        ("the upper water follows the air", YEAR, 2 * YEAR, MARK),
        ("the record of Hawaii", 35.2 * YEAR, None, ACID),
        ("the deep sea fills up", 10 * YEAR, 1e3 * YEAR, WATER),
        ("lime on the sea floor dissolves", 1e3 * YEAR, 1e4 * YEAR, SHELL),
        ("rock takes the gas for good", 1e4 * YEAR, 1e6 * YEAR, BICARB))


def x(seconds):
    return (math.log10(seconds) - LO) / (HI - LO) * WIDE


@figure("p2-13-time-scales", size=(FULL, 2.8), kind="graph", aspect="auto",
        alt="Six bars on a logarithmic scale of time from 1 second to 1 million years. Half of the gas reacts with water in 19 seconds. The upper "
            "water follows the air in 1 to 2 years. The record of Hawaii has 35 years. The deep sea fills up in 10 to 1000 years. Lime on the "
            "sea floor dissolves in 1000 to 10,000 years. Rock takes the gas in 10,000 to 1 million years.")
def time_scales(c):
    for t, words in ((1, "1 s"), (60, "1 min"), (3600, "1 h"), (86400, "1 day"), (YEAR, "1 year"), (100 * YEAR, "100 years"), (1e4 * YEAR, "10,000"),
                     (1e6 * YEAR, "1 million years")):
        c.segment((x(t), 0), (x(t), 5.3), color="light", width=0.6, layer=BACK)
        c.text((x(t), 0), words, pos="below", tick=True, gap=4)
    c.segment((0, 0), (WIDE, 0), width=0.9)
    for k, (words, a, b, col) in enumerate(ROWS):
        y = 4.85 - 0.85 * k
        if b is None:
            c.points([(x(a), y)], color=col, r=4)
        else:
            c.path([(x(a), y - 0.2), (x(b), y - 0.2), (x(b), y + 0.2), (x(a), y + 0.2)], closed=True, width=0.5, fill=tint(col, 0.35))
        if k == 0:
            c.text((x(a) + 0.3, y), words, pos="right", gap=0)
        else:
            c.text((x(a) - 0.25, y), words, pos="left", gap=0, halo=True)
