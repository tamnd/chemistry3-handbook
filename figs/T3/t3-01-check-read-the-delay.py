"""T3, Chapter 1, fig:www-check-read-the-delay. An invented substance in use and the harm that people measure."""

import math

from _t3 import MASS, WRONG, page, says, words
from _t3_01 import graph, in_use
from chb.figlib import FULL, figure


@figure("t3-01-check-read-the-delay", size=(FULL, 2.75), kind="graph",
        alt="A graph over 50 years. The mass in use is an S-shaped curve that climbs from near zero to 80 thousand tonnes, steepest"
            " at the year 24. The measured harm lies at zero until the year 30, at a point P, and then climbs.")
def views(c):
    page(c, FULL, 2.75)
    f = graph(c, (1.4, 1.25, 12.8, 5.6), (0, 50), (0, 90), range(0, 51, 10), range(0, 81, 20), "years", "thousand tonnes in use")
    f.curve(in_use, 0, 50, color=MASS, width=1.8)
    f.curve(((0, 30), (0.8, 0.8)), color=WRONG, width=1.6, dash="dashed")
    f.curve(lambda t: 0.8 + 46 * (1 - math.exp(-(((t - 30) / 13) ** 2))), 30, 50, color=WRONG, width=1.6, dash="dashed")
    f.point(30, 0.8, color=WRONG, r=2.8)
    words(c, *f(30.6, -0.4 + 7), "P", pos="left", colour=WRONG)
    words(c, *f(23, 64), "in use", pos="left", colour=MASS)
    words(c, *f(41.5, 10), ["the harm that", "people measure"], pos="right", colour=WRONG)
    says(c, 13.2, 0.25, "invented")
