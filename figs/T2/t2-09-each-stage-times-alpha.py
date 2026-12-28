"""T2, Chapter 9, fig:dst-each-stage-times-alpha. The two products on an axis of ratios, with steps of the same length."""

import math

from _t2 import says
from _t2_09 import ALPHA, FULL, GREY, X_B, X_D, boils, dot, minimum_stages, page, rect, shade, words

from chb.figlib import figure

N = minimum_stages()


@figure("t2-09-each-stage-times-alpha", size=(FULL, 3.2), kind="graph",
        alt="An axis of the ratio of A to B from 0.01 to 100, where each mark is a factor of ten. Between 1 to 19 and 19 to 1 fit six equal "
            "steps and a part of a seventh. Beside it stands a second ladder with the same steps in shares, which are small, large and "
            "small.")
def views(c):
    page(c, FULL, 3.2)
    low, high = 0.9, 7.1
    v = lambda r: low + (high - low) * (math.log10(r) + 1.6) / 3.2                                 # noqa: E731
    u = lambda x: low + (high - low) * x                                                           # noqa: E731
    r = X_B / (1 - X_B)
    rungs = [r * ALPHA ** k for k in range(7)] + [X_D / (1 - X_D)]
    assert round(math.log(rungs[-1] / rungs[0]) / math.log(ALPHA), 2) == round(N, 2) and boils(0.5)
    c.arrow((2.6, low - 0.1), (2.6, high + 0.25), color="ink", width=1.0)
    for t, s in ((0.1, "1 : 10"), (1, "1 : 1"), (10, "10 : 1")):
        c.segment((2.5, v(t)), (2.7, v(t)), color="ink", width=1.0)
        words(c, 2.35, v(t), s, pos="left")
    c.arrow((9.4, low), (9.4, high + 0.25), color="ink", width=1.0)
    for x in (0, 0.5, 1):
        c.segment((9.3, u(x)), (9.5, u(x)), color="ink", width=1.0)
        words(c, 9.15, u(x), f"{x:g}", pos="left")
    for i, (a, b) in enumerate(zip(rungs, rungs[1:], strict=False), 1):
        xa, xb = a / (1 + a), b / (1 + b)
        ink = shade((xa + xb) / 2)
        rect(c, 3.5, v(a), 5.0, v(b), colour="ink", fill=ink, k=0.0, width=0.9)
        words(c, 5.2, (v(a) + v(b)) / 2, "0.4 of a step" if i == 7 else f"$\\times\\,{ALPHA:g}$", pos="right", colour=GREY)
        rect(c, 10.3, u(xa), 11.8, u(xb), colour="ink", fill=ink, k=0.0, width=0.9)
    dot(c, (3.05, v(rungs[0])), shade(X_B))
    dot(c, (3.05, v(rungs[-1])), shade(X_D))
    words(c, 0.4, 7.75, "ratio of A to B", pos="right")
    words(c, 8.3, 7.75, "share of A", pos="right")
    words(c, 12.0, u(0.95), "95 \\%", pos="right")
    words(c, 12.0, u(0.05), "5 \\%", pos="right")
    words(c, 5.2, v(rungs[-1]) + 0.35, "19 : 1", pos="right")
    words(c, 5.2, v(rungs[0]) - 0.3, "1 : 19", pos="right")
    says(c, 13.2, 7.75, "computed")
