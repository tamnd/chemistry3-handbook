"""P6, Chapter 7, fig:keq-loose. The turn of the two ends of ethane: levels between three humps, a spring, and a free turn."""

import numpy as np
from _p6_07 import ENERGY, FULL, GREY, KELVIN_CM, MANY, MARK, SMALL, STORE, WAY, cos, curve, exp, graph, page, pi, radians, sin, sqrt, tint, words

from chb.figlib import figure

HUMP, F, STEP = 1024.0, 4 * 2.51967, 289.0        # in 1/cm: the height, the constant of the turn against each other, the first step


def ladder(top=90):
    """The levels of the turn in 1/cm, counted from the lowest one."""
    m = np.arange(-top, top + 1)
    h = np.diag(F * m * m + HUMP / 2)
    for i in range(len(m) - 3):
        h[i, i + 3] = h[i + 3, i] = HUMP / 4
    e = np.linalg.eigvalsh(h)
    return e - e[0]


LEVELS = ladder()


def true(t):
    return float(np.exp(-LEVELS * KELVIN_CM / t).sum()) / 3


def as_spring(t):
    return 1 / (1 - exp(-STEP * KELVIN_CM / t))


def free(t):
    return sqrt(pi * t / (F * KELVIN_CM)) / 3


@figure("p6-07-loose-parts", size=(FULL, 2.8), kind="graph",
        alt="Left: ethane seen along its middle bond, with three hydrogens in front and three behind in the gaps. Right: the sum against the "
            "temperature from 0 to 1000 kelvin. The line of the levels starts at 1 with the line of the spring, and climbs to 3.3. The spring "
            "reaches 2.9, the free turn 4.9.")
def f(c):
    page(c, FULL, 2.8)
    assert [f"{q(298.15):.2f}" for q in (as_spring, free, true)] == ["1.33", "2.68", "1.38"] and round(100 * (1 - as_spring(1000) / true(1000))) == 11
    x0, y0 = 2.45, 4.0
    for k in range(3):
        for a, far, color, fill in ((90 + 120 * k, 0, WAY, tint(WAY, 0.93)), (30 + 120 * k, 1, STORE, tint(STORE, 0.6))):
            u, v = cos(radians(a)), sin(radians(a))
            r0 = 0.62 if far else 0
            c.segment((x0 + r0 * u, y0 + r0 * v), (x0 + 1.35 * u, y0 + 1.35 * v), color=color, width=2.0, **({} if far else {"layer": MARK}))
            c.circle((x0 + 1.55 * u, y0 + 1.55 * v), 0.24, color=color, fill=fill, width=0.9, layer=MARK)
            words(c, x0 + 1.55 * u, y0 + 1.55 * v, "H", color=color, size=SMALL)
    c.circle((x0, y0), 0.62, color="ink", fill="white", width=1.2)
    words(c, x0, 1.2, "in front: blue", size=SMALL, color=WAY)
    words(c, x0, 0.7, "behind: grey", size=SMALL, color=GREY)
    g = graph(c, (5.9, 1.35, 12.9, 6.2), (0, 1000), (0, 5), [0, 250, 500, 750, 1000], [0, 1, 2, 3, 4, 5], "$T$ / K", "sum of the turn")
    curve(c, g, true, 15, 1000, MANY, "levels", (870, 3.4), width=2.0, pos="left")
    curve(c, g, as_spring, 15, 1000, ENERGY, "a spring", (800, 2.05), dash="dashed")
    curve(c, g, free, 15, 1000, GREY, "a free turn", (500, 3.95), dash="dashed", pos="left")
    c.circle(g(298.15, true(298.15)), 0.09, color="ink", fill="white", width=1.2, layer=MARK)
    words(c, *g(298, 0.75), "1.38 at 298 K", size=SMALL)
