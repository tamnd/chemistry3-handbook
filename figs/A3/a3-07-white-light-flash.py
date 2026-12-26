"""A3, Chapter 7, fig:ift-flash. Thirteen of a lamp's many waves, and the sum of all."""

import math

from _a3_07 import ONE, THREE, TWO, curve, foothold, frame, line, page, say, total
from chb.figlib import FULL, figure


@figure("a3-07-white-light-flash", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Above, thirteen waves of different length drawn on top of each other. All have their top at the path difference zero, and further out there is one at each height. "
            "Below, the sum of all: a tall flash at zero and nearly nothing beside it.")
def white_light_flash(c):
    page(c, FULL, 3.0)
    many = [(500 + 50 * k, math.exp(-(((50 * k - 1000) / 600) ** 2) / 2)) for k in range(61)]
    g = frame(c, (-25, 25), (-1, 1), (0.6, 5.2, 13.0, 7.2))
    for k in range(13):
        nu = 700 + 175 * k
        curve(c, g, lambda t, n=nu: total([(n, 1)], 1e-4 * t), (ONE, TWO, THREE)[k % 3], 0.6, n=500)
    say(c, 0.6, 4.75, "each colour has its own wave", pos="right", small=True)
    top = float(total(many, 0))
    h = frame(c, (-25, 25), (-0.62, 1), (0.6, 1.3, 13.0, 4.4))
    line(c, h, -25, 0, 25, 0)
    curve(c, h, lambda t: total(many, 1e-4 * t) / top, "ink", 1.7, n=700)
    say(c, h(2.2, 0)[0], 4.0, "all in step: the flash", pos="right")
    say(c, 0.6, 2.75, "the sum of all", pos="right", small=True)
    foothold(c, h, (-20, -10, 0, 10, 20), drop=0.32)
    say(c, 13.0, 0.35, "path difference in micrometres", pos="left", small=True, hue="muted")
