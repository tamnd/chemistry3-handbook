"""P7, Chapter 7, fig:btv-error-of-the-short-forms. How far the two short forms are off."""

import math

from _p7 import STRUT, page
from _p7_07 import butler_volmer, heat, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

U = 1000 * heat()


def straight(v):
    """By how many percent the straight line is too small."""
    return 100 * (1 - v / U / butler_volmer(v / 1000))


def single(v):
    """By how many percent the form with one exponential is too large."""
    return 100 * (math.exp(0.5 * v / U) / butler_volmer(v / 1000) - 1)


assert round(straight(10), 1) == 0.6 and round(single(60)) == 11 and 5.0 < straight(29) < 5.2 and 4.9 < single(78) < 5.1


def cross(fun, low, high):
    """Where fun passes 5 percent."""
    rising = fun(high) > fun(low)
    for _ in range(60):
        m = (low + high) / 2
        low, high = (m, high) if (fun(m) < 5) == rising else (low, m)
    return low


@figure("p7-07-error-of-the-short-forms", size=(FULL, 2.8), kind="graph",
        alt="The error in percent against the overpotential from 0 to 120 millivolts. The error of the straight line grows from zero and passes 5 "
            "percent at 29 millivolts. The error of one exponential comes down from above and passes 5 percent at 78 millivolts. "
            "Between them both lie above 5 percent.")
def error(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 120), (0, 30), box=(1.3, 1.25, 12.6, 6.0))
    f.axes("", "", "", "", xticks=(0, 20, 40, 60, 80, 100, 120), yticks=(0, 5, 10, 20, 30), over=0.15)
    names(c, f, r"overpotential $\eta$, mV", "error, percent of the current", down=0.85, up=0.2)
    top = next(v / 10 for v in range(10, 1200) if straight(v / 10) > 30)
    start = next(v / 10 for v in range(10, 1200) if single(v / 10) < 30)
    f.curve(straight, 0.01, top, color="accent", width=1.6, dash="dashed")
    f.curve(single, start, 120, color="ink", width=1.6)
    c.segment(f(0, 5), f(120, 5), width=0.9, dash="dotted")
    for fun, a, b in ((straight, 5, 60), (single, 50, 120)):
        v = cross(fun, a, b)
        c.segment(f(v, 0), f(v, 5), width=0.9, dash="dotted")
        c.text(f(v, 1.4), STRUT + f"{v:.0f} mV", pos="right", gap=3)
    c.text(f(71, 23), STRUT + "the straight line", pos="right", color="accent", gap=0)
    c.text(f(34, 28), STRUT + "one exponential", pos="left", gap=0)
    c.text(f(118, 5), STRUT + "5 percent", pos="above left", gap=2)
