"""T6, Chapter 2, fig:rfd-try-first-order. ln c of the fourteen invented readings, and the line of the first-order fit to the first nine."""

import math

from _t6 import mol, page, plot, says, words
from _t6_02 import ALL, K1, ONE, line, readings

from chb.figlib import FULL, figure


@figure("t6-02-try-first-order", size=(FULL, 3.3), kind="graph",
        alt="The natural logarithm of the concentration against time from 0 to 200 minutes. The first nine rings lie on a dashed "
            "straight line. The five later rings lie far above it.")
def views(c):
    page(c, FULL, 3.3)
    at = plot(c, (1.5, 1.5, 12.8, 7.0), (0, 210), (-3, 0), (0, 25, 50, 75, 100, 150, 200), (-3, -2, -1, 0), "time, min", "ln c, with c in mol/L", ytick=lambda v: str(v).replace("-", "−"))
    c.segment(at(0, 0), at(3 / K1, -3), color=ONE, dash="dashed", width=1.7)
    readings(c, at, ALL, math.log)
    words(c, *at(48, -2.3), "the line of first order", pos="right", colour=ONE)
    words(c, *at(32, -0.17), "nine early readings", pos="right")
    words(c, *at(128, -0.85), "five later ones", pos="right")
    says(c, 13.2, 0.35, "invented readings")
