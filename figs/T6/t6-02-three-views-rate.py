"""T6, Chapter 2, fig:rfd-three-views-rate. The rate as a colour that fades, as molecules that change, and as a slope that gets flatter. First order, a half in ten minutes."""

import math

from _t6 import A, GREY, curve, mark, mol, page, plot, rect, says, scatter, words
from _t6_02 import law
from _vessels import batch

from chb.figlib import FULL, figure


@figure("t6-02-three-views-rate", size=(FULL, 3.5), kind="three-views",
        alt="Three rows for the start, 10 and 20 minutes, and three columns. The liquid in a pot gets paler. In a box 24, 12 and 6 "
            "molecules of A are left. On the right a falling curve has three tangents, steep, less steep and flat.")
def views(c):
    page(c, FULL, 3.5)
    rows = [(0, "start", 24), (10, "10 min", 12), (20, "20 min", 6)]
    for k, (t, name, n) in enumerate(rows):
        y = 6.0 - 2.35 * k
        words(c, 0.15, y + 0.75, name, pos="right", gap=0)
        batch(c, 2.6, y, w=1.7, h=1.45, left=n / 24, stir=False)
        rect(c, 4.6, y - 0.1, 7.2, y + 1.6, colour=GREY, width=0.9)
        pts = scatter(24, 4.65, y - 0.05, 7.15, y + 1.55, r=0.1, seed=7 + k)
        for i, p in enumerate(pts):
            mol(c, *p, "A" if (i * 7) % 24 < n else "B", r=0.1)
        if k < 2:
            words(c, 5.9, y - 0.43, f"{n // 2} change", colour="mutedtext")
    words(c, 2.6, 8.35, "a colour")
    words(c, 5.9, 8.35, "molecules")
    words(c, 10.8, 8.35, "a slope")
    at = plot(c, (8.7, 1.6, 12.9, 7.1), (0, 25), (0, 1), (0, 10, 20), (0, 0.5, 1), "time, min", "share of A left", ytick=lambda v: f"{v:g}")
    f = law(1, math.log(2) / 10)
    curve(c, at, f, 0, 25, colour=A)
    for t, d0, d1 in ((0, 0, 7), (10, 5, 6), (20, 6, 5)):
        s = -math.log(2) / 10 * f(t)
        c.segment(at(t - d0, f(t) - s * d0), at(t + d1, f(t) + s * d1), color="ink", width=1.3)
        mark(c, *at(t, f(t)))
    mol(c, 2.0, 0.42, "A")
    words(c, 2.2, 0.42, "A", pos="right", gap=0)
    mol(c, 3.0, 0.42, "B")
    words(c, 3.2, 0.42, "B", pos="right", gap=0)
    says(c, 13.2, 0.4, "model of a first-order step")
