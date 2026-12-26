"""F7, Chapter 13, fig:wlp-order-length. The shortest sum of two turned steps for the orders 3 to 12."""

import math

from _f7_13 import RIGHT, WRONG, page

from chb.figlib import FULL, figure


@figure("f7-13-order-against-length", size=(FULL, 2.35), kind="graph",
        alt="A graph with the order of the turn from 3 to 12 to the right and the length of the shortest sum of two turned steps upward. A line marks the length 1. The points for 3 and 6 lie on the line, the point for 4 above it. All the others lie below it.")
def f(c):
    page(c, FULL, 2.35)
    X, Y = (lambda n: 1.7 + 1.18 * (n - 3)), (lambda v: 0.95 + 2.75 * v)
    c.arrow((1.0, Y(0)), (13.1, Y(0)), width=0.9)
    c.arrow((1.0, Y(0)), (1.0, 5.45), width=0.9)
    for v in (0.5, 1.0, 1.5):
        c.segment((0.92, Y(v)), (1.0, Y(v)), width=0.8)
        c.text((0.55, Y(v)), f"{v:.1f}", size="small")
    c.segment((1.0, Y(1)), (12.9, Y(1)), color="muted", width=1.0, dash="dashed")
    c.text((10.6, Y(1) + 0.25), "the shortest step itself", size="small", color="mutedtext")
    for n in range(3, 13):
        sums = [abs(2 * math.cos(math.pi * k / n)) for k in range(1, n)]
        least = min(v for v in sums if v > 1e-9)
        good = least > 1 - 1e-9
        assert good == (n in (3, 4, 6))
        c.segment((X(n), Y(0)), (X(n), Y(least)), color=RIGHT if good else WRONG, width=2.2)
        if good:
            c.circle((X(n), Y(least)), 0.13, color=RIGHT, fill=RIGHT)
        else:
            c.path([(X(n), Y(least) + 0.17), (X(n) + 0.15, Y(least) - 0.1), (X(n) - 0.15, Y(least) - 0.1)], closed=True, color=WRONG, fill="white", width=1.4)
        c.text((X(n), Y(least) + (0.4 if n not in (3, 6) else 0.36)), f"{least:.3g}", size="small")
        c.text((X(n), 0.72), str(n), size="small")
    c.text((7.0, 0.25), "order of the turn", size="small")
    c.text((1.35, 5.72), "shortest sum of two turned steps", size="small", pos="right")
