"""P2, Chapter 10, fig:sto-point-or-curve. Acid moves the point of the water, warmth moves the curve of the stone."""

import math

from _p2_10 import ACID, AIR, KSP, MARK

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as pl

# log10 K = A + B T + C/T + F log10 T for calcite, Ball and Nordstrom 1991, Table 2
A, B, C, F = -171.9065, -0.07799300, 2839.3190, 71.59500


def product(t):
    k = t + 273.15
    return 10 ** (A + B * k + C / k + F * math.log10(k))


K25, K90 = product(25) * 1e12, product(90) * 1e12       # in (micromole per litre) squared
assert abs(K25 / (KSP * 1e12) - 1) < 0.01
X, Y = AIR["ca"] * 1e6, AIR["co3"] * 1e6                  # water full of limestone in outside air
assert round(X) == 488 and round(Y, 1) == 6.8 and 4.3 < K25 / K90 < 4.5


def frame(c, x0):
    f = pl.Frame(c, (0, 1000), (0, 15), box=(x0, 0, x0 + 8.4, 6.8))
    f.axes(ch.tex("Ca^2+"), ch.tex("CO3^2-"), xunit="\\text{µmol/L}", yunit="\\text{µmol/L}", xticks=[0, 500, 1000], yticks=[0, 5, 10, 15],
           grid=False)
    return f


def curve(c, f, k, colour):
    lo = k / 13.8
    c.path([f(lo * (1000 / lo) ** (i / 60), k / (lo * (1000 / lo) ** (i / 60))) for i in range(61)], color=colour, width=1.8)


@figure("p2-10-point-or-curve", size=(FULL, 2.9), kind="graph",
        alt="Two maps with calcium on the flat axis and carbonate on the upright axis. Left, acid: one curve, and an arrow goes "
            "from a point on the curve straight down to a point far below it. Right, warmth: the point stays, and a second "
            "curve for 90 degrees lies below the curve for 25 degrees, so the point is now above the curve.")
def point_or_curve(c):
    f, g = frame(c, 0), frame(c, 14.6)
    for h in (f, g):
        curve(c, h, K25, "ink")
    c.text(f(500, 18.4), "acid: the point moves")
    c.text(g(500, 18.4), "warmth: the curve moves")
    c.arrow(f(X, Y), f(X, Y / 10), color=ACID, width=1.6)
    c.circle(f(X, Y), 0.17, color="ink", width=0.8, fill="white")
    c.circle(f(X, Y / 10), 0.17, color=None, fill=ACID)
    c.text(f(X + 45, 2.4), "stone dissolves", pos="right", gap=0, color=ACID)
    curve(c, g, K90, MARK)
    c.arrow(g(330, K25 / 330 - 0.5), g(330, K90 / 330 + 0.4), color=MARK, width=1.4)
    c.circle(g(X, Y), 0.17, color="ink", width=0.8, fill="white")
    c.text(g(X + 40, Y + 1.2), "stone forms", pos="right", gap=0)
    c.text(g(330, 10.8), "25 °C", pos="right", gap=0)
    c.text(g(700, 2.4), "90 °C", pos="right", gap=0, color=MARK)
