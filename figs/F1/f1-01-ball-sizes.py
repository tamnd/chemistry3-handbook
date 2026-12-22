"""F1, Chapter 1, fig:uni-ball-sizes. Two neighbours in ice, 2.76 Å apart, and balls of the radii that 6π and 4π give at 25 °C."""

import math

from _f1_01 import DIFFUSION, NUMBER, UNIT, WHOLE
from _f1_01b import hidden_length

from chb.figlib import FULL, figure, tint

LENGTH = 10 * hidden_length(25, DIFFUSION[25])       # Å
STICK, SLIP = LENGTH / (6 * math.pi), LENGTH / (4 * math.pi)
assert round(STICK, 2) == 1.07 and round(SLIP, 2) == 1.60


@figure("f1-01-ball-sizes", size=(FULL, 1.95), kind="drawing",
        alt="On the left two circles that touch, two neighbours in ice with their centres 2.76 ångströms apart. In the middle a smaller ball "
            "with the radius 1.07 ångströms, from six pi. On the right a larger ball with the radius 1.60 ångströms, from four pi.")
def ball_sizes(c):
    c.fixed = 1.0
    k, y = 0.98, 1.6
    r = 1.38 * k
    for x in (r, 3 * r):
        c.circle((x, y), r, fill=tint(NUMBER, 0.8), color=NUMBER, width=1.1)
        c.circle((x, y), 0.06, fill="ink", color="none")
    c.segment((r, y), (3 * r, y), color="ink", width=1.0)
    c.text((2 * r, y + 1.55), "ice, 2.76 Å", pos="center")
    for x, size, colour, words, name in ((7.4, STICK, WHOLE, "1.07 Å", r"with $6\pi$"), (11.2, SLIP, UNIT, "1.60 Å", r"with $4\pi$")):
        c.circle((x, y), size * k, fill=tint(colour, 0.8), color=colour, width=1.1)
        c.segment((x, y), (x + size * k, y), color="ink", width=1.0)
        c.circle((x, y), 0.06, fill="ink", color="none")
        c.text((x, y + 0.35), words, pos="center")
        c.text((x, y + size * k + 0.35), name, pos="center", color=colour)
