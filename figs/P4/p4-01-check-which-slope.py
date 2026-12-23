"""P4, Chapter 1, fig:rat-check-which-slope. Three curves without names, for A -> 2 B + 3 C."""

import math

from _p4_01 import WIDE, frame, page

from chb.figlib import figure

NU = (3, 2, -1)


@figure("p4-01-check-which-slope", size=(WIDE, 2.0), kind="graph",
        alt="Concentration against time with three curves without names. Curve 1 rises most steeply and ends highest. Curve 2 "
            "rises less and ends at two thirds of that height. Curve 3 falls to zero from half the height at which curve 2 ends.")
def which(c):
    page(c, WIDE, 2.0)
    f = frame(c, (0, 5), (0, 3.2), (0.9, 0.75, 9.3, 4.35))
    f.axes("\\text{time}", "\\text{concentration}", xticks=(), yticks=(), over=0.35)
    for i, nu in enumerate(NU):
        y = lambda t, nu=nu: (1 if nu < 0 else 0) + nu * (1 - math.exp(-t))  # noqa: E731
        f.curve(y, 0, 5, color="ink", dash=("solid", "dashed", "dash dot")[i])
        c.label(f(5 if nu > 0 else 1.6, y(5 if nu > 0 else 1.6)), str(i + 1), pos="right" if nu > 0 else "above right", gap=4)
