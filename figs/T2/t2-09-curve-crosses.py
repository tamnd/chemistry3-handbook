"""T2, Chapter 9, fig:dst-curve-crosses. Ethanol and water at 101 kPa, measured, and the upper corner enlarged."""

import csv

from _t2 import says
from _t2_09 import FULL, GREY, MOLECULES, ROOT, WRONG, dot, graph, page, rect, words

from chb.figlib import figure

with (ROOT / "data/T2/ethanol-water-2026/extract/at-101-kpa.csv").open(encoding="utf-8") as f:
    POINTS = [(float(r["x1"]), float(r["y1"])) for r in csv.DictReader(f)]
ALL = sorted({*POINTS, (0.0, 0.0), (1.0, 1.0)})
A, B = next((p, q) for p, q in zip(ALL, ALL[1:], strict=False) if p[0] > 0.5 and p[1] >= p[0] and q[1] < q[0])
CROSS = A[0] + (B[0] - A[0]) * (A[1] - A[0]) / ((A[1] - A[0]) - (B[1] - B[0]))
assert len(POINTS) == 43 and round(CROSS, 2) == 0.90


@figure("t2-09-curve-crosses", size=(FULL, 3.4), kind="graph",
        alt="The square for ethanol and water with 43 measured points. The curve climbs steeply at the left, then runs flat and comes down to the "
            "diagonal at 0.90. In the enlarged corner from 0.85 to 0.95 the points lie above the diagonal on the left of 0.90 and below it "
            "on the right.")
def views(c):
    page(c, FULL, 3.4)
    g = graph(c, (1.4, 1.5, 7.2, 7.3), (0, 1), (0, 1), [0, 0.2, 0.4, 0.6, 0.8, 1], [0, 0.2, 0.4, 0.6, 0.8, 1], "$x$, ethanol in the liquid",
              "$y$, ethanol in the vapour")
    c.path([g(0, 0), g(1, 1)], color=GREY, width=0.9)
    c.path([g(*p) for p in ALL], color=MOLECULES, width=0.8)
    for p in POINTS:
        dot(c, g(*p), MOLECULES, r=0.05)
    a, b = 0.85, 0.95
    rect(c, *g(a, a), *g(b, b), colour="ink", width=1.0)
    h = graph(c, (8.6, 2.6, 13.0, 7.0), (a, b), (a, b), [0.85, 0.9, 0.95], [0.85, 0.9, 0.95], over=0)
    rect(c, 8.6, 2.6, 13.0, 7.0, colour="ink", width=1.0)
    c.path([h(a, a), h(b, b)], color=GREY, width=0.9)
    near = [p for p in ALL if a - 0.03 < p[0] < b + 0.03]
    cut = []
    for p, q in zip(near, near[1:], strict=False):
        for i in range(51):
            m = (p[0] + (q[0] - p[0]) * i / 50, p[1] + (q[1] - p[1]) * i / 50)
            if a <= m[0] <= b and a <= m[1] <= b:
                cut.append(m)
    c.path([h(*m) for m in cut], color=MOLECULES, width=0.9)
    for p in POINTS:
        if a <= p[0] <= b and a <= p[1] <= b:
            dot(c, h(*p), MOLECULES)
    c.path([h(CROSS, a), h(CROSS, CROSS)], color=WRONG, width=1.2, dash="dashed")
    words(c, *h(CROSS + 0.002, 0.857), "0.90", pos="right", colour=WRONG)
    words(c, 10.8, 1.75, "the corner, enlarged", colour="mutedtext")
    says(c, 13.2, 7.7, "measured")
