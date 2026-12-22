"""F3, Chapter 7, fig:rep-bars-overlap. Three pairs of means with bars of ± u and ± 2u, and whether the difference is clear."""

import math

from _f3_07 import GOOD, MEAN, RANGE, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CLEAR = 2 * math.sqrt(2)
PAIRS = [(2.4, "not clear"), (3.4, "clear"), (4.4, "clear")]
assert [d > CLEAR for d, _ in PAIRS] == [False, True, True] and [d > 4 for d, _ in PAIRS] == [False, False, True]


@figure("f3-07-bars-overlap", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Three pairs of upright bars. At a distance of 2.4 u the thick parts are apart, the thin parts overlap, and the difference is "
            "not clear. At 3.4 u the thin parts still overlap, but the difference is clear. At 4.4 u the thin parts are apart too, and the "
            "difference is clear.")
def bars_overlap(c):
    f = ph.Frame(c, (0, 12), (-3.4, 7.0))
    for i, (d, word) in enumerate(PAIRS):
        x = 2 + 4 * i
        ok = d > CLEAR
        for dx, y, colour in ((-0.45, 0, READ), (0.45, d, RANGE)):
            c.segment(tuple(f(x + dx, y - 2)), tuple(f(x + dx, y + 2)), color=colour, width=1.0)
            c.segment(tuple(f(x + dx, y - 1)), tuple(f(x + dx, y + 1)), color=colour, width=3.4)
            c.point(f(x + dx, y), color=colour, r=3.0)
            c.segment(tuple(f(x + dx - 0.18, y - 2)), tuple(f(x + dx + 0.18, y - 2)), color=colour, width=1.0)
            c.segment(tuple(f(x + dx - 0.18, y + 2)), tuple(f(x + dx + 0.18, y + 2)), color=colour, width=1.0)
        thick = "± u: apart"
        thin = "± 2u: apart" if d > 4 else "± 2u: overlap"
        c.text(f(x + 0.85, d - 0.1), thick, pos="right", gap=0, size="footnotesize")
        c.text(f(x + 0.85, d - 1.15), thin, pos="right", gap=0, size="footnotesize")
        c.text(f(x - 0.1, -3.0), f"distance {d} u: {word}", pos="center", color=GOOD if ok else MEAN)
