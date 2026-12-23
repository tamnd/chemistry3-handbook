"""A1, Chapter 13, fig:ubg-days. Five results in one hour and five on five days, with their standard deviations."""

import numpy as np
from _a1_13 import ANALYTE, STRUT, TITRANT, W, dot, graph, page, whisker
from chb.figlib import FULL, figure

H = 2.6
HOUR, DAYS = (498.1, 497.0, 498.9, 497.6, 498.4), (498.0, 493.1, 500.6, 495.2, 497.4)
assert [f"{np.mean(d):.1f} {np.std(d, ddof=1):.1f}" for d in (HOUR, DAYS)] == ["498.0 0.7", "496.9 2.8"]


@figure("a1-13-within-and-between-days", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two groups of five points in milligrams. The five of one hour lie close together around 498.0, with a short bar of 0.7. The five of five days lie between 493 and 501 around 496.9, with a bar of 2.8.")
def days(c):
    page(c, FULL, H)
    f = graph(c, (0, 14), (491, 503), (1.3, 1.1, W - 0.2, 5.7), "", "result in mg", [], range(492, 503, 2))
    for x0, data, colour, name in ((0.8, HOUR, ANALYTE, "five in one hour"), (7.8, DAYS, TITRANT, "one on each of five days")):
        m, s = np.mean(data), np.std(data, ddof=1)
        for k, v in enumerate(data):
            dot(c, f(x0 + 0.8 * k, v), colour, 0.11)
        whisker(c, f(x0 + 4.2, m - s), f(x0 + 4.2, m + s), colour, 3.0)
        c.text(f(x0 + 4.45, m), STRUT + f"{s:.1f} mg", pos="right")
        c.text((f(x0 + 2.3, 491)[0], 0.65), STRUT + name)
    c.segment(f(7, 491), f(7, 503), color="light", width=0.9)
