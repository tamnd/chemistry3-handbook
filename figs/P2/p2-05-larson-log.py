"""P2, Chapter 5, fig:far-larson-log. ln K against 1/T for 10 atm, and what the line leaves over."""

import math

from _p2_05 import BACKWARD, ZERO_C
from _p2_05_lab import OWN, TEMPS, A, B

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

X = [1000 / (ZERO_C + t) for t in TEMPS]
Y = [2 * math.log(OWN[t, 10]) for t in TEMPS]
LEFT = [y - A - B * x for x, y in zip(X, Y, strict=True)]
assert f"{max(map(abs, LEFT)):.3f}" == "0.041"


@figure("p2-05-larson-log", size=(WIDE, 3.6), aspect="auto", kind="graph",
        alt="Two graphs against 1000 divided by the temperature in kelvin, from 1.25 to 1.7. Above, ln K for 10 atmospheres: eight "
            "points from minus 11.2 at 500 degrees Celsius to minus 6.4 at 325 degrees, on a rising straight line. Below, "
            "the distance of each point from the line. All lie between minus 0.05 and plus 0.05.")
def larson_log(c):
    xr, xt = (1.25, 1.7), (1.3, 1.4, 1.5, 1.6, 1.7)
    f = pl.Frame(c, xr, (-12, -6), box=(0, 6.6, 20.0, 17.0))
    f.axes("", "\\ln K", xticks=xt, xticklabels=[""] * 5, yticks=range(-12, -5), over=(0.8, 0.7))
    c.segment(*(f(x, A + B * x) for x in (1.27, 1.69)), color="ink", width=1.0)
    c.points(f.pts(X, Y), color=BACKWARD, r=2.6)
    for i, t in enumerate(TEMPS):
        if t in (325, 400, 500):
            c.text(f(X[i], Y[i]), f"{t} °C", pos="below right" if t == 500 else "above left", gap=4)
    c.label(f(1.48, -10.8), "\\Delta H^\\circ = -103.0 \\pm 0.7\\ \\mathrm{kJ/mol}", pos="right")
    g = pl.Frame(c, xr, (-0.1, 0.1), box=(0, 0, 20.0, 4.2))
    g.axes("1000/T", "", "K^{-1}", xticks=xt, yticks=(-0.1, 0, 0.1), over=(0.8, 0.5))
    c.segment(g(xr[0], 0), g(xr[1], 0), color="ink", width=0.8)
    c.points(g.pts(X, LEFT), color=BACKWARD, r=2.2)
    c.text(g(xr[0], 0.1), "distance from the line", pos="above right", gap=8)
