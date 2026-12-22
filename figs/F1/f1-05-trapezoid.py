"""F1, Chapter 5, fig:are-trapezoid. The same area with a flat top, with a slanted top and with a parabola."""

import math

from _f1_05 import AREA, CURVE, GAP, simpson, trapezoids

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def f(x):
    return 1 / x


def parabola(x):
    """Through the curve at 1, 2 and 3."""
    return 1 - (x - 1) / 2 + (x - 1) * (x - 2) / 6


@figure("f1-05-trapezoid", size=(FULL, 2.3), kind="graph",
        alt="Three pictures of the curve 1 over x between 1 and 3. In the first, a rectangle as high as the left end has the area 2. "
            "In the second, a straight line joins the two ends and the area is 1.333. In the third, a parabola goes through the "
            "ends and the middle, close to the curve, and the area is 1.111. The true area is 1.099.")
def trapezoid(c):
    xs = [1 + 0.05 * i for i in range(41)]
    assert all(abs(parabola(x) - f(x)) < 1e-12 for x in (1, 2, 3))
    assert round(2 * f(1), 3) == 2 and round(trapezoids(f, 1, 1, 3), 3) == 1.333 and round(simpson(f, 2, 1, 3), 3) == 1.111
    assert round(math.log(3), 3) == 1.099
    tops = (("flat top", lambda x: f(1), "2.000"), ("slanted top", lambda x: 1 - (x - 1) / 3, "1.333"), ("parabola", parabola, "1.111"))
    for i, (name, top, size) in enumerate(tops):
        g = ph.Frame(c, (0.6, 3.4), (0, 1.35), box=(5.4 * i, 0, 5.4 * i + 4.6, 4.4))
        line = [g(x, top(x)) for x in xs]
        c.polygon([g(1, 0), *line, g(3, 0)], fill=tint(GAP, 0.6), color="none", width=0)
        c.polygon([g(1, 0), *(g(x, min(f(x), top(x))) for x in xs), g(3, 0)], fill=tint(AREA, 0.65), color="none", width=0)
        g.axes("", "", "", "", xticks=(1, 2, 3), yticks=(0, 1), yticklabels=("0", "1") if i == 0 else ("", ""), over=0.2)
        c.curve([g(0.76 + 0.05 * k, f(0.76 + 0.05 * k)) for k in range(53)], color=CURVE, width=1.6)
        c.path(line, color=GAP, width=1.2)
        for x in (1, 3) if i < 2 else (1, 2, 3):
            c.segment(g(x, 0), g(x, top(x)), color=GAP, width=0.8)
        for x in ((1,), (1, 3), (1, 2, 3))[i]:
            c.point(g(x, f(x)), color=GAP, r=2.4)
        c.text((5.4 * i + 2.6, 5.1), name, pos="center")
        c.text(g(2 if i < 2 else 1.5, 0.17), size, pos="center", color=AREA)
