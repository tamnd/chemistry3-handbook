"""B2, Chapter 13, far and near."""

import math

from _b2_13 import DOWN, GREY, MARK, graph, page, tint, words
from _b2_numbers import BODY, R, step

from chb.figlib import FULL, figure

H = 3.1


@figure("b2-13-far-and-near", size=(FULL, H), kind="graph",
        alt="Ten rows, one for each step of glycolysis, on an axis of the quotient Q over K prime in powers of ten. Steps 1, 3 and 10 have full dots between one millionth and one thousandth. The other seven stand near one, inside a pale band.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (-6, 1), (0.4, 10.6), (1.6, 1.25, 12.9, 7.1), range(-6, 2), range(1, 11), r"$Q/K'$", xl=[rf"$10^{{{k}}}$" if k else "1" for k in range(-6, 2)], yl=[str(11 - k) for k in range(1, 11)], down=0.9)
    words(c, 0.45, 7.45, "step", pos="right")
    a, b = f(-1, 0.4), f(1, 10.6)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint("#6B7280", 0.88), color=None)
    c.segment(f(0, 0.4), f(0, 10.6), color="ink", width=1.4)
    words(c, f(0, 0)[0], 7.45, "at rest")
    for n in range(1, 11):
        x, far = step(n) / (R * BODY * math.log(10)), n in (1, 3, 10)
        assert far == (x < -2)
        c.segment(f(0, 11 - n), f(x, 11 - n), color=DOWN if far else GREY, width=1.6 if far else 1.0)
        c.circle(f(x, 11 - n), 0.13, fill=DOWN if far else "white", color=DOWN if far else "ink", width=1.1, layer=MARK)
    p, q = f(-4.95, 5.05), f(-2.05, 5.95)
    c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill="white", color=None)
    words(c, f(-3.5, 5.5)[0], f(0, 5.5)[1], "three steps are far from rest", DOWN)
