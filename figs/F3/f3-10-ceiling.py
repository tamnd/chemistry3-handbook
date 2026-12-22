"""F3, Chapter 10, fig:odd-ceiling. The largest G that N readings can have, and the limit of the test of Grubbs."""

import math

from _f3_10 import FAR, FLOUR, READ, farthest, frame, limit, near, tint

from chb.figlib import FULL, figure


def top(n):
    return (n - 1) / math.sqrt(n)


@figure("f3-10-ceiling", size=(FULL, 3.3), kind="graph", aspect="auto",
        alt="A graph over the number of readings from 3 to 30. The ceiling climbs from 1.15 at 3 to 2.85 at 10, 4.69 at 24 and 5.3 at 30. The "
            "limit of Grubbs climbs from 1.15 to 2.29, 2.80 and 2.91. The room between them is shaded; it is closed at 3 and opens to the "
            "right. A dashed line at 3 meets the ceiling at 11 readings. The 28.95 of the flour lies at 4.66, close under the ceiling.")
def ceiling(c):
    ns = list(range(3, 31))
    assert near(top(24), 4.695, 3) and top(10) < 3 < top(11) and top(5) < 2 < top(6)
    f = frame(c, (0, 31), (0, 5.6), (0, 0, 12.2, 7.0), x="N", y="G", xticks=[3, 5, 10, 15, 20, 24, 30], yticks=[1, 2, 3, 4, 5])
    c.polygon([f(n, top(n)) for n in ns] + [f(n, limit(n)) for n in reversed(ns)], fill=tint(READ, 0.8), color=tint(READ, 0.8), width=0.2)
    c.segment(f(0, 3), f(30.5, 3), color="muted", width=0.7, dash="dashed")
    for n in ns:
        c.point(f(n, top(n)), color=FAR, r=1.7)
        c.point(f(n, limit(n)), color=READ, r=1.7)
    c.text(f(16.5, 4.35), "ceiling $(N-1)/\\sqrt{N}$", pos="center", color=FAR, gap=0)
    c.text(f(21, 2.35), "limit of Grubbs, 5 percent", pos="center", color=READ, gap=0)
    c.text(f(0.3, 3.0), "three times $s$", pos="above right", color="muted", gap=2)
    g = farthest(FLOUR)
    c.segment(f(24, limit(24)), f(24, g), color=FAR, width=0.6)
    c.point(f(24, g), color=FAR, hollow=True, r=4.0)
    c.text(f(24.6, 4.2), "28.95 in the flour", pos="right", color=FAR, gap=0)
