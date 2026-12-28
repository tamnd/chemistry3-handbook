"""T2, Chapter 9, fig:dst-azeotrope-in-table-29. Chloroform and acetone at 35.17 °C, measured by Zawidzki in 1900."""

import csv

from _t2 import says
from _t2_09 import FULL, GREY, MOLECULES, ROOT, VAPOUR, dot, graph, page, words

from chb.figlib import figure

with (ROOT / "data/P3/zawidzki-1900/extract/table-29.csv").open(encoding="utf-8") as f:
    ROWS = [(float(r["x_percent"]) / 100, float(r["y_percent"]) / 100 if r["y_percent"] else None, float(r["total_mmHg"])) for r in csv.DictReader(f)]
PAIRS = [(x, y) for x, y, _ in ROWS if y is not None and 0 < x < 1]
LEFT, RIGHT = 0.5812, 0.661
assert any(abs(x - LEFT) < 1e-9 for x, _ in PAIRS) and round(min(p for *_, p in ROWS), 1) == 248.4
SHARES = [0, 0.2, 0.4, 0.6, 0.8, 1]


@figure("t2-09-azeotrope-in-table-29", size=(FULL, 3.2), kind="graph",
        alt="On the left measured points of vapour against liquid, below the diagonal up to 0.58 and above it from 0.66. On the right the total "
            "pressure, which falls from 344 millimetres of mercury to 248 near 0.6 and climbs again to 293. Two dotted lines at 0.58 and 0.66 run "
            "through both pictures.")
def views(c):
    page(c, FULL, 3.2)
    g = graph(c, (1.3, 1.5, 6.2, 6.6), (0, 1), (0, 1), SHARES, SHARES, "$x$, chloroform in the liquid", "$y$, chloroform in the vapour")
    h = graph(c, (8.0, 1.5, 12.9, 6.6), (0, 1), (240, 350), SHARES, [240, 260, 280, 300, 320, 340], "$x$, chloroform in the liquid", "total pressure in mmHg")
    c.path([g(0, 0), g(1, 1)], color=GREY, width=0.9)
    for f, lo, hi in ((g, 0, 1), (h, 240, 350)):
        for x in (LEFT, RIGHT):
            c.path([f(x, lo), f(x, hi)], color="ink", width=0.9, dash="dotted")
    for x, y in PAIRS:
        dot(c, g(x, y), MOLECULES, r=0.065)
    for x, _, p in ROWS:
        dot(c, h(x, p), VAPOUR, r=0.065)
    says(c, 13.2, 7.6, "measured")
