"""P3, Chapter 10, fig:mix-consistent-or-not. The two areas of the test of Gibbs and Duhem for two mixtures of 1900."""

import math

import numpy as np
from _p3 import page
from _p3_10 import CS2_ACETONE, FIRST, P_ACETONE, P_CHLOROFORM, SECOND, pl, rows_39, tint

from chb.figlib import FULL, figure

H = 2.7
ONE = [(x, math.log(a * (1 - x) * P_ACETONE / (x * P_CHLOROFORM * b))) for x, a, b, _ in rows_39()]
_T = zip(CS2_ACETONE["x_percent"] / 100, CS2_ACETONE["p1_mmHg"], CS2_ACETONE["p2_mmHg"], strict=True)
TWO = sorted((float(x), math.log(a * (1 - x) * 343.8 / (x * 512.3 * b))) for x, a, b in _T if 0 < x < 1)


def fit(dots):
    """A smooth curve of the third degree through the dots, for the shading."""
    x, y = np.array(dots).T
    return np.polynomial.Polynomial.fit(x, y, 3)


@figure("p3-10-consistent-or-not", size=(FULL, H), kind="graph",
        alt="Two graphs of the logarithm of the ratio of the two activity coefficients against the mole fraction. For chloroform and "
            "acetone the dots rise from minus 0.6 to plus 0.7 and cross zero near 0.53. For carbon disulfide and acetone they fall "
            "from plus 1.2 to minus 1.8 and cross zero near 0.54. In each graph the shaded areas above and below zero are alike.")
def consistent_or_not(c):
    page(c, FULL, H)
    for k, (dots, top, words, areas) in enumerate(((ONE, 1, "chloroform and acetone", (0.21, 0.20)), (TWO, 2, "carbon disulfide and acetone", (0.39, 0.39)))):
        x0 = 1.0 + 6.7 * k
        f = pl.Frame(c, (0, 1), (-top, top), box=(x0, 0.7, x0 + 5.0, 5.6))
        g = fit(dots)
        xs = np.linspace(0, 1, 201)
        for sign, colour in ((1, FIRST), (-1, SECOND)):
            c.path([f(0, 0), *[f(x, max(0.0, sign * g(x)) * sign) for x in xs], f(1, 0)], color=None, closed=True, fill=tint(colour, 0.8))
        f.axes(r"x_{\mathrm{A}}", "", xticks=(0, 0.5, 1), yticks=(-top, -top / 2, 0, top / 2, top), over=0.15, xat=0, xticklabels=("", "", "1"))
        c.points(f.pts(*zip(*dots, strict=True)), r=1.9, color="ink")
        c.text((x0 + 2.5, 0.2), words)
        high, low = (f(0.8, 0), f(0.2, 0)) if k == 0 else (f(0.2, 0), f(0.8, 0))
        c.text(high + (0, 0.5), f"{areas[0]:.2f}", color=FIRST)
        c.text(low + (0, -0.5), f"{areas[1]:.2f}", color=SECOND)
        c.label((x0 + 0.15, 6.05), r"\ln(\gamma_{\mathrm{A}}/\gamma_{\mathrm{B}})", pos="right")
