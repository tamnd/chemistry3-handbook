"""A1, Chapter 13, fig:ubg-five-tablets. Five tablets, computed from the readings, their mean, and the label."""

import numpy as np
from _a1_13 import PRODUCT, STRUT, WRONG, W, dot, graph, page, whisker
from chb.figlib import FULL, figure

H = 2.5
READ, BLANK, IOD = (22.42, 22.82, 22.69, 22.38, 22.77), 0.06, 0.04994
MASS = [(v - BLANK) / 1000 * IOD * 2.5 * 176.12 * 1000 for v in READ]
MEAN, S = float(np.mean(MASS)), float(np.std(MASS, ddof=1))
assert [f"{m:.1f}" for m in (*MASS, MEAN)] == ["491.7", "500.5", "497.6", "490.8", "499.4", "496.0"] and f"{S:.1f}" == "4.5"


@figure("a1-13-five-tablets", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five points: 491.7, 500.5, 497.6, 490.8 and 499.4 mg. A sixth point is the mean, 496.0, with a bar of 2.0 mg to each side. A dashed line of the label stands at 500 mg.")
def five(c):
    page(c, FULL, H)
    f = graph(c, (0.4, 7.6), (487, 504), (1.3, 0.95, W - 0.2, 5.5), "", "vitamin C in mg", [1, 2, 3, 4, 5, 6.4], range(488, 505, 4), ["1", "2", "3", "4", "5", r"\text{mean}"])
    c.segment(f(0.4, 500), f(7.6, 500), color=WRONG, width=1.3, dash="dashed")
    c.text(f(7.5, 501.4), STRUT + "label 500", pos="left", color=WRONG)
    for k, m in enumerate(MASS, 1):
        dot(c, f(k, m), PRODUCT, 0.13)
        c.text(f(k, m), STRUT + f"{m:.1f}", pos="below" if k in (2, 3, 5) else "above", gap=6)
    u = S / 5**0.5
    whisker(c, f(6.4, MEAN - u), f(6.4, MEAN + u), "ink", 2.6)
    c.text(f(6.55, MEAN), STRUT + "496.0", pos="right")
