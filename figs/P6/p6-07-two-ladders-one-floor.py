"""P6, Chapter 7, fig:keq-two-ladders. Two shapes of one molecule on one scale of energy."""

from _p6_07 import ENERGY, FULL, GREY, MANY, SMALL, WAY, arrow, page, rungs, words

from chb.figlib import figure

E_Y, D_X, D_Y = 1.0, 0.95, 0.32                                                    # invented, cm on the page


@figure("p6-07-two-ladders-one-floor", size=(FULL, 2.8), kind="energy-profile",
        alt="An axis of energy upwards. At the top a line: zero, the separate atoms at rest. Far below stand two ladders. X starts lower "
            "and has wide steps. Y starts higher by the arrow delta E zero and has narrow steps.")
def f(c):
    page(c, FULL, 2.8)
    arrow(c, (0.8, 0.5), (0.8, 6.9))
    words(c, 1.0, 6.75, "energy", pos="right", size=SMALL)
    c.segment((0.8, 6.15), (12.9, 6.15), width=1.2)
    words(c, 7.0, 6.45, "zero: the atoms far apart and at rest", size=SMALL)
    y0 = 0.95
    for x, color, e, d, n, s in ((3.7, WAY, 0, D_X, 4, "X"), (9.3, MANY, E_Y, D_Y, 9, "Y")):
        rungs(c, x - 1.1, x + 1.1, y0 + e, d, range(n), color=color, width=1.8)
        words(c, x, y0 + e - 0.42, s, color=color)
        words(c, x, y0 + e + d * (n - 1) + 0.25, "...", color=color)
        c.segment((x, y0 + e + d * (n - 1) + 0.55), (x, 6.05), color=GREY, width=0.6, dash="dashed")
    c.segment((4.8, y0), (7.1, y0), color=WAY, width=0.8, dash="dashed")
    c.segment((5.9, y0 + E_Y), (8.2, y0 + E_Y), color=MANY, width=0.8, dash="dashed")
    arrow(c, (6.5, y0), (6.5, y0 + E_Y), color=ENERGY, width=1.6)
    words(c, 6.38, y0 + E_Y / 2, r"$\Delta E_0$", pos="left", color=ENERGY)
    words(c, 12.9, y0 + 0.4, "invented", pos="left", size=SMALL, color=GREY)
