"""P7, Chapter 13, fig:pwr-ageing-curves. Lost charge against the root of the number of cycles. Data: Zhu and others, 2022, CC BY 4.0."""

import csv
import math
import os

from _p7_01 import ROOT
from _p7_13 import MARK, graph, page, say

from chb.figlib import FULL, figure


def lost(cell):
    """(cycle, lost charge in mAh) from the first cycle on."""
    with open(os.path.join(ROOT, "data", "E1", "cell-ageing", "extract", "capacity.csv"), encoding="utf-8") as f:
        rows = [(int(r["cycle"]), float(r["capacity_mAh"])) for r in csv.DictReader(f) if r["cell"] == cell]
    return [(n, rows[0][1] - q) for n, q in rows if n <= 600 and q > 1000]      # one run of cell 35-1 broke off


CELLS = (("25-5", "#1D4ED8", "25 °C"), ("35-1", "#0F766E", "35 °C"), ("45-1", "#C2410C", "45 °C"))
near = min(lost("35-1"), key=lambda p: abs(p[0] - 100))
assert abs(near[1] - 198) < 6


@figure("p7-13-ageing-curves", size=(FULL, 3.0), kind="graph",
        alt="Lost charge in milliampere-hours against the square root of the number of cycles, with the numbers of cycles 25, 100, 225, 400 and 600 on the axis. The dots of the cells at 35 and 45 degrees run close to straight lines from the corner. The dots of the cell at 25 degrees "
            "begin lower and bend upward at the end.")
def ageing(c):
    page(c, FULL, 3.0)
    top = max(q for cell, _, _ in CELLS for _, q in lost(cell))
    top = 100 * math.ceil(top / 100)
    ns = (0, 25, 100, 225, 400, 600)
    f = graph(c, (0, 25), (0, top), (1.5, 1.25, 11.2, 6.7), [math.sqrt(n) for n in ns], range(0, top + 1, 200 if top > 600 else 100), "cycles, on an axis of square roots", "lost charge, mAh", xl=[str(n) for n in ns])
    for cell, colour, words in CELLS:
        pts = lost(cell)
        if cell != "25-5":
            k = sum(q * math.sqrt(n) for n, q in pts) / sum(n for n, _ in pts)
            c.segment(f(0, 0), f(25, 25 * k), color="muted", width=0.8)
        for n, q in pts:
            if q >= 0:
                c.circle(f(math.sqrt(n), q), 0.065, color=colour, fill=colour, layer=MARK)
        if cell == "45-1":
            say(c, f(15, 455), words, gap=0, color=colour)
        else:
            say(c, f(math.sqrt(pts[-1][0]), pts[-1][1]), words, pos="right", gap=6, color=colour)
