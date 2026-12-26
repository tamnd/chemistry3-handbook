"""O2, Chapter 12, fig:amn-problem-extract. The share of ions of three molecules against the pH. The curves have numbers and no names."""

import numpy as np
from _o2_12 import BUSY, PAIR, PARTNER, SINGLE, free, page, words

from chb.figlib import FULL, figure

H = 2.6


@figure("o2-12-problem-extract-by-ph", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three curves of the share of ions against the pH from 0 to 14. Curve 1 falls from 100 percent to 0 and passes the half at 4.6. Curve 2 rises and passes the half at 4.2. Curve 3 rises and passes "
            "the half at 10.")
def extract(c):
    page(c, FULL, H)

    def at(ph, f):
        return 1.75 + 0.79 * ph, 1.15 + 4.5 * f

    c.path([at(0, 0), (13.2, 1.15)], color="ink", width=1.0, arrow="->")
    c.path([at(0, 0), (1.75, 6.15)], color="ink", width=1.0, arrow="->")
    for ph in range(0, 15, 2):
        x, y = at(ph, 0)
        c.path([(x, y), (x, y - 0.1)], color="ink", width=1.0)
        words(c, x, y - 0.36, f"{ph}")
    for f in (0, 0.5, 1):
        x, y = at(0, f)
        c.path([(x, y), (x - 0.1, y)], color="ink", width=1.0)
        words(c, x - 0.2, y, rf"{100 * f:.0f}\,\%", pos="left")
    words(c, 13.0, 1.5, "pH")
    words(c, 2.0, 6.15, "ions", pos="right")
    ph = np.linspace(0, 14, 225)
    for f, colour, dash in ((1 - free(PARTNER["aniline"], ph), PAIR, "solid"), (free(4.20, ph), BUSY, "dashed"), (free(9.99, ph), SINGLE, "solid")):
        c.path([at(a, b) for a, b in zip(ph, f, strict=True)], color=colour, width=1.7, dash=dash)
    words(c, *at(3.0, 0.82), "1", PAIR)
    words(c, *at(6.3, 0.82), "2", BUSY)
    words(c, *at(10.0, 0.82), "3", SINGLE)
