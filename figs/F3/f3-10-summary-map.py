"""F3, Chapter 10, fig:odd-summary-map. The flour in three steps: look at the heap, ask how far, and report both results."""

import math

from _f3_10 import FAR, FLOUR, HEAP, MID, ONE_OUT, READ, farthest, limit, mean, median, near, piles, stdev

from chb.figlib import FULL, figure

FARG, LIMIT, TOP = farthest(FLOUR), limit(24), 23 / math.sqrt(24)
assert near(FARG, 4.66, 2) and near(LIMIT, 2.80, 2) and near(TOP, 4.695, 3)


@figure("f3-10-summary-map", size=(FULL, 2.3), panels=3, cols=3, kind="graph",
        alt="Three panels. Left: the heap of the flour with the median 3.385 inside it and the mean 4.28 outside, to the right. Middle: a scale of G "
            "from 0 to 5 with the limit at 2.80, the far value at 4.66 and the ceiling just above it at 4.695. Right: two results, 3.21 with a short "
            "bar without the far value, and 4.28 with a long bar with it.")
def summary_map(a, b, c):
    def x(v):
        return 1.15 * (v - 2)
    a.segment((x(2), 0), (x(5.4), 0), width=0.6)
    for t in (2, 3, 4, 5):
        a.tick((x(t), 0))
        a.label((x(t), 0), str(t), pos="below", size="footnotesize", tick=True)
    for v, k in piles([0.1 * round(10 * v) for v in HEAP]):
        a.point((x(v), 0.2 + 0.27 * k), color=READ, r=2.2)
    a.point((x(5.28), 0.2), color=FAR, r=2.2)
    a.arrow((x(median(FLOUR)), 2.75), (x(median(FLOUR)), 1.95), color=MID, width=1.1)
    a.text((x(median(FLOUR)), 2.75), "median", pos="above", color=MID, gap=2)
    a.arrow((x(mean(FLOUR)), 1.75), (x(mean(FLOUR)), 0.1), color=FAR, width=1.1)
    a.text((x(mean(FLOUR)), 1.75), "mean", pos="above", color=FAR, gap=2)
    a.caption = "look at the heap"

    def y(g):
        return 0.62 * g
    b.segment((1.0, 0), (1.0, y(5)), width=0.6)
    for t in range(6):
        b.tick((1.0, y(t)), direction=(1, 0))
        b.label((1.0, y(t)), str(t), pos="left", size="footnotesize", tick=True, gap=4)
    b.label((1.0, y(5)), "G", pos="above", gap=4)
    b.segment((1.0, y(LIMIT)), (3.0, y(LIMIT)), width=1.0)
    b.text((3.0, y(LIMIT)), "limit", pos="right", gap=2)
    b.segment((1.0, y(TOP)), (3.0, y(TOP)), color="muted", dash="dashed", width=1.0)
    b.text((3.0, y(TOP)), "ceiling", pos="right", color="muted", gap=2)
    b.point((1.9, y(FARG)), color=FAR, r=2.8)
    b.label((1.9, y(FARG)), "28.95", pos="below", color=FAR, gap=5)
    b.caption = "ask how far"

    for yy, d, words, colour in ((2.1, ONE_OUT, "without it", READ), (0.8, FLOUR, "with it", FAR)):
        m, u = mean(d), stdev(d) / math.sqrt(len(d))
        c.segment((x(m - u), yy), (x(m + u), yy), color=colour, width=1.3)
        c.point((x(m), yy), color=colour, r=2.8)
        c.label((x(m), yy), f"{m:.2f}", pos="above", color=colour, gap=4)
        c.text((x(m + u) if d is ONE_OUT else x(m), yy), words, pos="right" if d is ONE_OUT else "below", color=colour, gap=5)
    c.segment((x(2), 0), (x(5.4), 0), width=0.6)
    for t in (2, 3, 4, 5):
        c.tick((x(t), 0))
        c.label((x(t), 0), str(t), pos="below", size="footnotesize", tick=True)
    c.caption = "report both"
