"""E1, Chapter 10, fig:glu-problem-three-curves. Three films without their names."""

import math

from _e1_10 import CHAIN, GLUE_EDGE, OTHER, frame, page, words

from chb.figlib import FULL, figure


@figure("e1-10-problem-three-curves-of-mass", size=(FULL, 2.6), kind="graph",
        alt="One graph of the mass in grams, from 40 to 120, over six days. All three curves start at 100. K falls to 45 within the first day "
            "and stays there. L is a level line at 100. M rises slowly, and it is level at 112 from the fourth day.")
def mass(c):
    page(c, FULL, 2.6)
    at = frame(c, 2.0, 1.2, 9.2, 4.6, range(0, 7), range(40, 121, 20), "days", "")
    words(c, 1.35, 6.2, "grams")
    curves = (("M", lambda t: 100 + 12 / (1 + math.exp(-2.4 * (t - 2.0))) * (1 - math.exp(-1.5 * t)), GLUE_EDGE, "solid"),
              ("L", lambda t: 100.0, OTHER, "dashed"), ("K", lambda t: 45 + 55 * math.exp(-5 * t), CHAIN, "solid"))
    for name, f, colour, dash in curves:
        c.path([at(6 * k / 120, f(6 * k / 120)) for k in range(121)], color=colour, width=2.0, dash=dash)
        words(c, 11.45, at(6, f(6))[1], name, pos="right", gap=0)
    assert round(curves[0][1](6)) == 112 and round(curves[2][1](6)) == 45
