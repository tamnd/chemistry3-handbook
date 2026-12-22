"""P1, Chapter 13, fig:gas-ways-times-price. The curve of Maxwell as the product of a factor that grows and one that falls."""

import math

from _p1_13 import AIR, MARK, PUSH
from _p1_13_speed import top

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TOP = top(28.014, 300)
assert round(TOP) == 422
WAYS = lambda v: (v / TOP) ** 2  # noqa: E731
PRICE = lambda v: math.exp(-(v / TOP) ** 2)  # noqa: E731
BOTH = lambda v: WAYS(v) * PRICE(v)  # noqa: E731
assert WAYS(2 * TOP) == 4 and round(PRICE(TOP) / PRICE(2 * TOP)) == 20 and round(BOTH(TOP) / BOTH(2 * TOP)) == 5
PARTS = ((WAYS, 9.0, PUSH, "the ways: $v^2$", "4 times", (560, 4.9)), (PRICE, 1.12, MARK, "the price", "a 20th", (900, 0.17)),
         (BOTH, 0.42, AIR, "both together", "a 5th", (900, 0.13)))


@figure("p1-13-ways-times-price", size=(FULL, 2.2), panels=3, kind="graph",
        alt="Three graphs against the speed of a nitrogen molecule at 300 K. The first factor, the ways, rises as the square. The "
            "second, the price, falls from one toward zero. Their product rises, has its top at 422 m/s and falls. From 422 "
            "to 844 m/s the first grows 4 times, the second falls to a twentieth, and the product to a fifth.")
def ways_times_price(*panels):
    for c, (g, high, colour, name, words, place) in zip(panels, PARTS, strict=True):
        f = ph.Frame(c, (0, 1320), (0, high), box=(0, 0, 4.6, 3.5))
        f.axes("v", "", "m/s", "", [0, 422, 844], [], grid=False)
        c.caption = name.replace("$v^2$", "v²")
        end = min(1270, TOP * math.sqrt(high * 0.96)) if g is WAYS else 1270
        for v in (TOP, 2 * TOP):
            c.segment(f(v, 0), f(v, g(v)), color="muted", width=0.6, dash="dashed")
        f.curve(g, 0, end, color=colour, width=1.5)
        for v in (TOP, 2 * TOP):
            c.point(f(v, g(v)), color=colour, r=2.6)
        c.text(f(*place), words, color=colour, pos="right" if g is not WAYS else "center")
