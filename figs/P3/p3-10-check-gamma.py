"""P3, Chapter 10, fig:mix-check-gamma. Three pairs of coefficients for the questions. The second pair is impossible."""

import math

from _p3 import page
from _p3_10 import FIRST, SECOND, pl

from chb.figlib import WIDE, figure

H = 2.0
CASES = ((lambda x: math.exp(0.55 * (1 - x) ** 2), lambda x: math.exp(0.55 * x ** 2)),
         (lambda x: 1.0 - 0.45 * (1 - x) ** 2, lambda x: 1.0 + 0.55 * x ** 2),
         (lambda x: math.exp(-0.75 * (1 - x) ** 2), lambda x: math.exp(-0.75 * x ** 2)))


@figure("p3-10-check-gamma", size=(WIDE, H), kind="graph",
        alt="Three small graphs of the activity coefficients of A and B against the mole fraction of A. In picture 1 the one of A falls to 1 "
            "and the one of B rises from 1. In picture 2 both rise from left to right. In picture 3 the one of A rises to 1 and the one "
            "of B falls from 1.")
def check_gamma(c):
    page(c, WIDE, H)
    for k, (a, b) in enumerate(CASES):
        x0 = 0.75 + 3.45 * k
        f = pl.Frame(c, (0, 1), (0.4, 1.8), box=(x0, 0.9, x0 + 2.7, 4.2))
        f.axes(r"x_{\mathrm{A}}" if k == 2 else "", r"\gamma", xticks=(0, 1), yticks=(0.5, 1, 1.5), over=0.15)
        c.segment(f(0, 1), f(1, 1), color="muted", width=0.6)
        f.curve(a, color=FIRST)
        f.curve(b, color=SECOND, dash="dashed")
        ya, yb = (a(0.2), b(0.8))
        c.text(f(0.2, ya) + (0, 0.05 if ya > 1 else -0.05), "A", pos="above right" if ya > 1 else "below right", color=FIRST)
        c.text(f(0.8, yb) + (0, 0.05 if yb > 1 else -0.05), "B", pos="above left" if yb > 1 else "below left", color=SECOND)
        c.text((x0 + 1.35, 0.15), str(k + 1))
