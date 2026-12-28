"""T6, Chapter 13, section 3. The temperature that holds the product."""

import math

from _t6 import LINE, MADE, REAL, curve, mark, mol, page, plot, says, words
from _t6_13 import left

from chb.figlib import FULL, figure

H = 2.7

def hold(a):
    """The temperature at which the activity a gives the rate of 600 K, for a barrier of 80 kJ/mol."""
    return 1 / (1 / 600 - 8.314 / 80000 * math.log(1 / a))


@figure("t6-13-warmer-and-warmer", size=(FULL, H), kind="graph",
        alt="The temperature that holds the product, against the days. With a death that does not depend on warmth the curve climbs almost evenly from 600 kelvin and reaches the limit of 650 on day 178. With a death of twice the barrier it climbs ever faster and reaches 650 on day 66.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.35, 10.0, 5.6), (0, 200), (600, 660), (0, 50, 100, 150, 200), (600, 610, 620, 630, 640, 650), "day", "temperature, K", grid=True)
    k = math.log(2) / 100
    curve(c, at, lambda t: hold(left(t)), 0, 178, colour=REAL, width=2.2, dash="dashed")
    curve(c, at, lambda t: hold(math.sqrt(1 - 2 * k * t)), 0, 66, colour=MADE, width=2.4)
    c.segment(at(0, 650), at(200, 650), color=LINE, width=1.6)
    words(c, at(200, 650)[0] + 0.2, at(0, 650)[1], ["the limit of", "the steel"], pos="right")
    for t, col in ((66, MADE), (178, REAL)):
        mark(c, *at(t, 650), col, r=0.1)
        words(c, at(t, 650)[0], at(0, 650)[1] + 0.35, f"day {t}")
    words(c, *at(28, 636), ["warmth speeds", "up the death"], colour=MADE)
    words(c, *at(148, 621), ["a death that does not", "depend on warmth"], colour=REAL)
    says(c, 13.35, 0.2, "model, computed")
