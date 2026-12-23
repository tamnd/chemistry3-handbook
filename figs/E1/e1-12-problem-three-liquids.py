"""E1, Chapter 12, fig:pil-problem-three-liquids. Dissolved share against time, two hours in acid and then in the liquid of the gut."""

import math

import numpy as np
from _e1 import page
from _e1_12 import ACTIVE, COAT, block, tint, words

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph


def plain(t):
    return 100 * (1 - math.exp(-t / 0.2))


def waits(t):
    return t if t <= 2 else 2 + 98 * (1 - math.exp(-(t - 2) / 0.3))


def slow(t):
    return 100 * (1 - math.exp(-t / 7.65))


assert plain(1) > 99 and waits(2) == 2 and round(slow(2)) == 23
XS = np.concatenate([np.linspace(0, 4, 321), np.linspace(4.05, 12, 160)])


@figure("e1-12-problem-three-liquids", size=(FULL, 2.6), kind="graph",
        alt="The dissolved share in percent against the hours from 0 to 12. The first two hours are in acid. Curve P reaches almost 100 within an hour. Curve Q stays at 2 percent for two hours and then "
            "climbs to 100 within an hour and a half. Curve R climbs evenly, to 23 at two hours and about 79 at twelve.")
def three(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 12), (0, 100), box=(1.1, 1.0, 12.8, 5.3))
    a, b = f(0, 0), f(2, 100)
    block(c, a[0], a[1], b[0], b[1], color=None, fill=tint("#D9A441", 0.75), layer=BACK)
    f.axes("", "", "", "", xticks=range(13), yticks=range(0, 101, 20), over=(0.25, 0.6))
    for fn, col, dash in ((plain, ACTIVE, "solid"), (waits, COAT, "dashed"), (slow, "#0F6868", "solid")):
        c.path(f.pts(XS, [fn(x) for x in XS]), color=col, width=1.8, dash=dash)
    words(c, *f(0.75, 88), "P", color=ACTIVE, halo=True)
    words(c, *f(2.75, 70), "Q", color=COAT, halo=True)
    words(c, *f(7, 53), "R", color="#0F6868", halo=True)
    words(c, f(1, 0)[0], 5.55, "acid")
    words(c, f(7, 0)[0], 5.55, "liquid with the pH of the gut")
    words(c, 0.05, 6.15, "dissolved, percent", pos="right")
    words(c, 13.1, 0.4, "hours", pos="left")
