"""F7, Chapter 14, fig:flx-two-lines. Two equal lines whose atoms change places: the calculation for two places of equal strength."""

import math

import numpy as np
from _f7_14 import TURN, page

from chb.figlib import FULL, figure

APART = 3000.0                                                                     # waves per second
RATES = (300, 1500, 4000, 6664, 20000, 150000)


def signal(v, k):
    """The strength at v waves per second from the middle, when each atom jumps k times in a second."""
    t = 1 / (2 * k)                                                                 # the time of the exchange of two equal places
    return t * APART ** 2 / (v ** 2 + (2 * math.pi * t) ** 2 * (v - APART / 2) ** 2 * (v + APART / 2) ** 2)


@figure("f7-14-two-lines-meet", size=(FULL, 3.6), kind="spectrum",
        alt="Six curves one above the other. At the bottom, with 300 jumps in a second, there are two narrow lines 3000 waves per second apart. With 1500 and 4000 jumps they are wider and move together. With 6700 jumps they are one flat hill. With 20,000 and 150,000 jumps they are one narrow line in the middle.")
def lines(c):
    page(c, FULL, 3.6)
    v = np.linspace(-3600, 3600, 1441)
    c.text((0.35, 8.75), "jumps in a second", size="small", pos="right", gap=0, color="mutedtext")
    for j, k in enumerate(RATES):
        s = signal(v, k)
        tops = int(((s[1:-1] > s[:-2]) & (s[1:-1] >= s[2:])).sum())
        assert tops == (2 if k < math.pi * APART / math.sqrt(2) else 1), (k, tops)
        y = 1.15 + 1.22 * j
        one = k == 6664
        c.path([(7.9 + 5.0 * a / 3600, y + 0.98 * b / s.max()) for a, b in zip(v, s, strict=True)], color=TURN if one else "ink", width=2.0 if one else 1.4)
        c.text((2.2, y + 0.2), f"{round(k, -2):,}" if k >= 10000 else str(round(k, -2)), pos="left", gap=0, color=TURN if one else "ink")
        if one:
            c.text((0.35, y + 0.68), "just one hill", size="small", pos="right", gap=0, color=TURN)
    a, b = 7.9 - 5.0 * 1500 / 3600, 7.9 + 5.0 * 1500 / 3600
    for x in (a, b):
        c.segment((x, 0.75), (x, 1.05), color="muted", width=0.8)
    c.path([(a, 0.72), (b, 0.72)], arrow="<->", width=1.0)
    c.text((7.9, 0.35), "3000 waves per second", size="small")
    c.text((0.35, 0.35), "each drawn to one height", size="small", pos="right", gap=0, color="mutedtext")
