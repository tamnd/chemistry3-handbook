"""A1, Chapter 1, fig:qst-lab-data. What ten samples should do, computed, with free columns for the ten points of the reader."""

import math

from _a1 import ANALYTE, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

BAG, DARK = 100, 20
SIZES = (5, 20, 50)


def expected(n):
    p = DARK / BAG
    return n * p, math.sqrt(n * p * (1 - p) * (BAG - n) / (BAG - 1))


ROWS = [expected(n) for n in SIZES]
assert [(round(m, 6), round(s, 1)) for m, s in ROWS] == [(1, 0.9), (4, 1.6), (10, 2.0)]


@figure("a1-01-lab-two-colours-data", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph with three bars and three free columns. For 5 beans the bar is at 1 plus or minus 0.9, for 20 beans at 4 plus or minus 1.6, for 50 beans at 10 plus or "
            "minus 2.0 soybeans. Beside each bar is an empty column with lines for ten points.")
def data(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 3), (0, 17), box=(0.95, 0.95, 13.2, 5.8))
    c.text((1.15, 6.5), STRUT + "soybeans in the sample", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=(), yticks=(0, 5, 10, 15), grid=False)
    for k, (n, (m, s)) in enumerate(zip(SIZES, ROWS, strict=True)):
        x = f(k + 0.13, 0)[0]
        c.polygon([(x - 0.17, f(0, m - s)[1]), (x + 0.17, f(0, m - s)[1]), (x + 0.17, f(0, m + s)[1]), (x - 0.17, f(0, m + s)[1])], fill=tint(ANALYTE, 0.6), color=ANALYTE, width=0.8)
        c.segment((x - 0.25, f(0, m)[1]), (x + 0.25, f(0, m)[1]), color=ANALYTE, width=2.0)
        c.text((x, f(0, m + s)[1] + 0.02), STRUT + rf"${m:.0f} \pm {s:.1f}$", pos="above", color=ANALYTE)
        a, b = f(k + 0.3, 0)[0], f(k + 0.93, 0)[0]
        for v in range(0, 17):
            y = f(0, v)[1]
            c.segment((a, y), (b, y), color="light", width=0.8 if v % 5 == 0 else 0.4)
        for i in range(10):
            u = a + (b - a) * (i + 0.5) / 10
            c.segment((u, f(0, 0)[1]), (u, f(0, 0)[1] - 0.09), color="muted", width=0.6)
        c.segment((a, f(0, 0)[1]), (a, f(0, 16)[1]), color="light", width=0.8)
        c.segment((b, f(0, 0)[1]), (b, f(0, 16)[1]), color="light", width=0.8)
        c.text(((x + b) / 2, 0.4), STRUT + f"samples of {n}")
        c.text(((a + b) / 2, f(0, 16)[1] + 0.05), STRUT + "your ten", pos="above", color="mutedtext")
