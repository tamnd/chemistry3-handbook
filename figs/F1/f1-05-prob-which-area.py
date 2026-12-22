"""F1, Chapter 5, fig:are-prob-which-area. Three areas of one run, and two of them are the heat."""

import math

from _f1_05 import AREA, CURVE, trapezoids

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def cap(t):
    """The heat capacity in J/K, made up."""
    return 20 + 0.1 * (t - 100)


def temp(s):
    """The temperature after s seconds with 5.0 W, from the area of cap."""
    return 100 + (math.sqrt(400 + s) - 20) / 0.1


@figure("f1-05-prob-which-area", size=(FULL, 2.4), kind="graph",
        alt="Three graphs with a shaded area each. (a) Heat capacity in joules per kelvin against the temperature: a line from 20 at 100 "
            "kelvin to 30 at 200 kelvin. (b) Power in watts against the time: level at 5 for 500 seconds. (c) Temperature in "
            "kelvin against the time: from 100 to 200 kelvin in 500 seconds, with the area down to zero.")
def prob_which_area(c):
    assert abs(trapezoids(cap, 1, 100, 200) - 2500) < 1e-9 and abs(temp(500) - 200) < 1e-9
    assert all(abs((temp(s + 1e-3) - temp(s - 1e-3)) / 2e-3 * cap(temp(s)) - 5) < 1e-5 for s in (10, 200, 450))
    runs = ((cap, 100, 200, (80, 212), 38, (100, 150, 200), (0, 10, 20, 30), "(a) J/K", "temperature (K)"),
            (lambda s: 5, 0, 500, (0, 560), 7, (0, 250, 500), (0, 2, 4, 6), "(b) power (W)", "time (s)"),
            (temp, 0, 500, (0, 560), 240, (0, 250, 500), (0, 100, 200), "(c) kelvin", "time (s)"))
    for i, (fn, a, b, xr, top, xt, yt, up, along) in enumerate(runs):
        x0 = 5.45 * i
        f = ph.Frame(c, xr, (0, top), box=(x0, 0, x0 + 4.4, 4.2))
        xs = [a + (b - a) * k / 40 for k in range(41)]
        c.polygon([f(a, 0), *(f(x, fn(x)) for x in xs), f(b, 0)], fill=tint(AREA, 0.65), color="none", width=0)
        f.axes("", "", "", "", xticks=xt, yticks=yt, over=0.2)
        c.curve([f(x, fn(x)) for x in xs], color=CURVE, width=1.7)
        c.text((x0 - 0.5, 5.0), up, pos="right", gap=0)
        c.text((x0 + 4.4, -1.25), along, pos="left", gap=0)
