"""P2, Chapter 9, fig:buf-ratio-line. The pH of a buffer against the ratio of its partners: a straight line."""

import math

from _p2_09 import ACID, BASE, ethanoate

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

PK = 4.76
MARKS = ((-2, "1 : 100"), (-1, "1 : 10"), (0, "1 : 1"), (1, "10 : 1"), (2, "100 : 1"))
assert all(abs(ethanoate(100 / (1 + 10 ** k), 100 - 100 / (1 + 10 ** k)) - PK - k) < 0.02 for k in (-1, 0, 1, 2))


@figure("p2-09-ratio-line", size=(0.9 * FULL, 3.0), kind="graph", aspect="auto",
        alt="The pH against the ratio of ethanoate to ethanoic acid on a scale of powers of ten. A straight line goes from "
            "2.76 at 1 to 100 over 3.76 at 1 to 10, 4.76 at 1 to 1 and 5.76 at 10 to 1 to 6.76 at 100 to 1. Bars above the "
            "graph show the shares of 100 particles: 1, 9, 50, 91 and 99 of them are the base.")
def ratio_line(c):
    pl.plot_frame(c, -2.4, 2.4, 2, 7, x="[\\mathrm{A^-}] : [\\mathrm{HA}]", y="\\mathrm{pH}", xticks=[k for k, _ in MARKS],
                  xticklabels=[w for _, w in MARKS], yticks=range(2, 8))
    c.curve([(-2.4, PK - 2.4), (2.24, PK + 2.24)], color="accent", width=1.6)
    for k, _ in MARKS:
        c.point((k, PK + k), color="ink", r=2.6)
        c.label((k, PK + k), f"{PK + k:.2f}", pos="below right", tick=True, gap=3)
        share = 1 / (1 + 10.0 ** -k)
        x0, x1, y0, y1 = k - 0.4, k + 0.4, 8.0, 8.4
        cut = x0 + (x1 - x0) * (1 - share)
        c.path([(x0, y0), (cut, y0), (cut, y1), (x0, y1)], closed=True, fill=tint(ACID, 0.45), color=None)
        c.path([(cut, y0), (x1, y0), (x1, y1), (cut, y1)], closed=True, fill=tint(BASE, 0.45), color=None)
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=0.7)
        n = round(100 * share)
        c.label((k, 8.45), f"{100 - n}\\,|\\,{n}", pos="above", tick=True, gap=1)
    c.label((-2.5, 8.2), "\\mathrm{HA}\\,|\\,\\mathrm{A^-}", pos="left", gap=0, tick=True)
    assert math.isclose(PK, 4.76)
