"""F3, Chapter 10, fig:odd-both-results. The copper in the flour after five treatments, each with one standard uncertainty."""

import math

from _f3_10 import FAR, FLOUR, HEAP, MID, ONE_OUT, READ, mad, mean, median, near, stdev

from chb.figlib import FULL, figure


def usual(d):
    return mean(d), stdev(d) / math.sqrt(len(d))


# The uncertainty of a median is sqrt(pi/2) = 1.2533 times that of a mean, for a bell; the scatter is 1.4826 times the MAD.
ROWS = (("keep all, mean", *usual(FLOUR), FAR),
        ("without 28.95, mean", *usual(ONE_OUT), READ),
        ("without 28.95 and 5.28, mean", *usual(HEAP), READ),
        ("keep all, median", median(FLOUR), 1.2533 * 1.4826 * mad(FLOUR) / math.sqrt(24), MID),
        ("keep all, far votes limited (NIST)", 3.21, 0.14, "ink"))          # NIST TN 1900, example E22
PRINT = ((4.28, 1.08), (3.21, 0.14), (3.11, 0.11), (3.39, 0.13), (3.21, 0.14))
assert all(near(m, a, 2) and near(u, b, 2) for (_, m, u, _), (a, b) in zip(ROWS, PRINT, strict=True))


@figure("f3-10-both-results", size=(FULL, 2.4), kind="graph",
        alt="Five results on one axis from 3 to 5.4 micrograms per gram, each with a bar of one standard uncertainty. Keep all, mean: 4.28 with a "
            "long bar of 1.08. Without 28.95: 3.21 with 0.14. Without 28.95 and 5.28: 3.11 with 0.11. Median of all: 3.39 with 0.13. NIST, "
            "far votes limited: 3.21 with 0.14.")
def both_results(c):
    def x(v):
        return 3.0 * (v - 2.9)
    for k, ((words, m, u, colour), (a, b)) in enumerate(zip(ROWS, PRINT, strict=True)):
        y = -0.8 * k
        c.text((-0.25, y), words, pos="left", color=colour, gap=0)
        c.segment((x(m - u), y), (x(m + u), y), color=colour, width=1.3)
        for e in (m - u, m + u):
            c.segment((x(e), y - 0.12), (x(e), y + 0.12), color=colour, width=1.0)
        c.point((x(m), y), color=colour, r=3.0)
        if k:
            c.text((x(m + u) + 0.2, y), f"{a:.2f}({round(100 * b)})", pos="right", color=colour, gap=0)
        else:
            c.text((x(m), y + 0.35), "4.28(1.08)", pos="center", color=colour, gap=0)
    base = -4.0
    c.segment((0, base), (x(5.5), base), width=0.6)
    for t in (3.0, 3.5, 4.0, 4.5, 5.0, 5.5):
        c.tick((x(t), base))
        c.label((x(t), base), f"{t:.1f}", pos="below", size="footnotesize", tick=True)
    c.text((x(4.2), base - 0.95), "copper in µg/g", pos="center", gap=0)
