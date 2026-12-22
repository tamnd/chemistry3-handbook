"""F3, Chapter 7, fig:rep-bars-that-say-nothing. Two means with bars of ± 1, and what the difference is worth for three meanings."""

import math

from _f3_07 import MEAN, RANGE, READ, SPREAD, T95, ruler

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

N, GAP = 9, 1.5
ROWS = [("standard deviations", 1 / math.sqrt(N), SPREAD), ("ranges for 95 in 100", 1 / T95[N - 1], RANGE),
        ("standard uncertainties", 1.0, MEAN)]
WIDTHS = [2 * math.sqrt(2) * u for _, u, _ in ROWS]
assert [round(w, 2) for w in WIDTHS] == [0.94, 1.22, 2.83]


@figure("f3-07-bars-that-say-nothing", size=(FULL, 2.6), aspect="auto", panels=2, cols=2, kind="graph",
        alt="On the left two points at 5.0 and 6.5, each with a bar of plus-minus 1. On the right the difference 1.5 three times. If the bars "
            "are standard deviations its range goes from 0.6 to 2.4, if they are ranges for 95 in 100 from 0.3 to 2.7, and if they are "
            "standard uncertainties from minus 1.3 to 4.3, across zero.")
def bars_that_say_nothing(cs):
    a, b = cs
    f = ph.Frame(a, (0, 3), (3, 8.4))
    f.axes("", "", xticks=[], yticks=[4, 5, 6, 7, 8], over=(0, 0.1), grid=False)
    for x, y in ((1, 5.0), (2, 6.5)):
        a.segment(tuple(f(x, y - 1)), tuple(f(x, y + 1)), color=READ, width=1.4)
        for e in (-1, 1):
            a.segment(tuple(f(x - 0.08, y + e)), tuple(f(x + 0.08, y + e)), color=READ, width=1.2)
        a.point(f(x, y), color=READ, r=2.8)
    for x in (1, 2):
        a.text(f(x, 2.6), f"sample {x}", pos="center", size="footnotesize")
    a.text(f(0, 8.9), "as printed", pos="right", gap=0)
    g = ph.Frame(b, (-1.8, 4.8), (0, 5.4))
    ruler(b, g, [-1, 0, 1, 2, 3, 4], ["−1", "0", "1", "2", "3", "4"])
    b.segment(tuple(g(0, 0)), tuple(g(0, 5.2)), width=0.7)
    for i, ((words, _, colour), w) in enumerate(zip(ROWS, WIDTHS)):
        y = 3.85 - 1.62 * i
        b.segment(tuple(g(GAP - w, y)), tuple(g(GAP + w, y)), color=colour, width=2.0)
        b.point(g(GAP, y), color=colour, r=2.8)
        b.text(g(0.12, y + 0.68), words, pos="right", gap=0, size="footnotesize", color=colour)
    b.text(g(-1.8, 5.9), "the difference, if the bars are", pos="right", gap=0)
