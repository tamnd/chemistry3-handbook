"""P7, Chapter 1, fig:mob-same-ion-two-jobs. Spreading to the right against walking to the left."""

import math

from _p7 import CATION, STRUT, WATER, ion, page, tint

from chb.figlib import BACK, FULL, figure

L, X0, X1, Y0, Y1 = 4.2, 1.0, 12.4, 2.15, 4.75       # the concentration falls by the factor e on the way L (cm of the drawing)


def places(n):
    """n places whose density falls as exp(-x/L): equal shares of the area under the curve, at three heights."""
    a = 1 - math.exp(-(X1 - X0) / L)
    xs = [X0 - L * math.log(1 - a * (k + 0.5) / n) for k in range(n)]
    return [(x, Y0 + 0.35 + 0.62 * (1, 3, 0, 2)[k % 4]) for k, x in enumerate(xs)]


@figure("p7-01-same-ion-two-jobs", size=(FULL, 2.6), kind="particles",
        alt="A tube with a plus plate at the right end and a minus plate at the left end. Plus ions are crowded at the left and "
            "become fewer to the right. An arrow above the tube points to the right: spreading. An arrow below points to the "
            "left: driven by the field.")
def two_jobs(c):
    page(c, FULL, 2.6)
    c.path([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    c.segment((X0, Y0), (X1, Y0), width=1.0)
    c.segment((X0, Y1), (X1, Y1), width=1.0)
    for x, sign in ((X0 - 0.35, "-"), (X1, "+")):
        c.path([(x, Y0), (x + 0.35, Y0), (x + 0.35, Y1), (x, Y1)], closed=True, width=0.8, fill=tint("#57606B", 0.5))
        for y in (2.55, 3.45, 4.35):
            c.label((x + 0.175, y), sign, pos="center")
    pts = places(22)
    near = min(math.dist(p, q) for i, p in enumerate(pts) for q in pts[:i])
    assert near > 0.5, near
    for x, y in pts:
        ion(c, x + 0.12, y, 1, 0.17)
    c.arrow((4.6, 5.3), (8.8, 5.3), color=CATION, width=1.6)
    c.text((6.7, 5.42), STRUT + "spreading: from many to few", pos="above", gap=0)
    c.arrow((8.8, 1.6), (4.6, 1.6), color=CATION, width=1.6)
    c.text((6.7, 1.45), STRUT + "driven by the field", pos="below", gap=0)
    c.text((X0, 1.3), STRUT + "much of the ion", pos="right", gap=0)
    c.text((X1, 1.3), STRUT + "little of it", pos="left", gap=0)
