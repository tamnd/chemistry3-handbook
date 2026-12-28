"""T6, Chapter 2, fig:rfd-problem-slope. A first-order curve from 0.80 with 0.020 per minute, and its tangent at 30 minutes."""

import math

from _t6 import A, curve, mark, mol, page, plot, says
from _t6_02 import same

from chb.figlib import FULL, figure


@figure("t6-02-problem-slope", size=(FULL, 3.3), kind="graph",
        alt="A falling curve of concentration against time from 0.80 mol/L. A straight tangent touches it at 30 minutes at 0.44. "
            "The tangent meets the left axis at 0.70 and the bottom axis at 80 minutes.")
def views(c):
    page(c, FULL, 3.3)
    f = lambda t: 0.8 * math.exp(-0.02 * t)
    same(f(30), 0.439, 3)
    at = plot(c, (1.4, 1.5, 12.6, 7.0), (0, 100), (0, 0.9), (0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8), "time, min", "concentration, mol/L", grid=True, ytick=lambda v: f"{v:.1f}" if v else "0")
    curve(c, at, f, 0, 100, colour=A, width=1.9)
    g = lambda t: f(30) - 0.02 * f(30) * (t - 30)
    same(g(0), 0.70, 2)
    same(g(80), 0.0, 2)
    c.segment(at(0, g(0)), at(80, g(80)), color="ink", width=1.4)
    mark(c, *at(30, f(30)))
    says(c, 13.2, 0.35, "invented numbers")
