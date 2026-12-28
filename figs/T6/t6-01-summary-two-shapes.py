"""T6, Chapter 1, summary. The chapter in four pictures."""

import math

from _t6 import LINE, REAL, TANK, TUBE, page, panel, tint, words
from _t6_01 import FULL, figure
from _vessels import tank, tube

H = 2.75


@figure("t6-01-summary-two-shapes", size=(FULL, H), kind="story",
        alt="Three pictures. A tank with a rectangle: it works at one point, the last one. A tube with the area under the curve: it passes all points in turn. A curve with a valley: a tank to the bottom, then a tube.")
def way(c):
    page(c, FULL, H)

    def rise(x):
        return 0.16 / (1 - 0.82 * x)

    def valley(x):
        return 0.2 + 2.9 * (x - 0.5) ** 2

    for k, name in enumerate(("Tank: one point", "Tube: all points in turn", "Valley: first one, then the other")):
        x0 = 0.1 + 4.45 * k
        panel(c, x0, 0.1, x0 + 4.35, 6.85, name, (TANK, TUBE, REAL)[k])
        a, b, w, h = x0 + 0.7, 0.55, 3.0, 2.9
        f = valley if k == 2 else rise

        def at(x, y, a=a, b=b, w=w, h=h):
            return a + w * x, b + h * y

        cut = (1.0, 0.0, 0.5)[k]
        if cut:
            (p, q), (r, s) = at(0, 0), at(cut, f(cut))
            c.path([(p, q), (r, q), (r, s), (p, s)], closed=True, color=TANK, width=1.4, fill=tint(TANK, 0.65))
        if k:
            c.path([at(cut, 0), *[at(cut + (1 - cut) * i / 40, f(cut + (1 - cut) * i / 40)) for i in range(41)], at(1, 0)], closed=True, color=None, width=0, fill=tint(TUBE, 0.55))
        c.path([at(i / 60, f(i / 60)) for i in range(61)], color=REAL, width=2.2)
        c.path([(a, b + h + 0.15), (a, b), (a + w + 0.2, b)], color=LINE, width=1.0)
        m = x0 + 2.17
        if k != 1:
            tank(c, m if k == 0 else m - 0.75, 4.35, w=1.0, h=1.1, reach=0.4, stir=False, arrows=False)
        if k:
            tube(c, m - 1.0 if k == 1 else m + 0.4, 4.79, length=2.0 if k == 1 else 1.1, h=0.45, reach=0.25, left=lambda s: math.exp(-2 * s) if s < 2 else 0)
