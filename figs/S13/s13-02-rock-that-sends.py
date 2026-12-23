"""S13, Chapter 2, fig:foi-source. A grain of a radioactive substance in a block of lead with one narrow hole."""

import math

from _s13 import page
from _s13_02 import LEAD, PROTON, alpha

from chb.figlib import WIDE, figure, tint


@figure("s13-02-rock-that-sends", size=(WIDE, 1.45), kind="drawing",
        alt="A cut through a block of lead with a small grain in the middle. Particles leave the grain in all directions and stop "
            "in the lead. One narrow hole lets some of them out, and they form a beam to the right.")
def rock_that_sends(c):
    page(c, WIDE, 1.45)
    x, y = 2.3, 1.84
    c.polygon([(0.4, 0.25), (4.2, 0.25), (4.2, y - 0.17), (x, y - 0.17), (x, y + 0.17), (4.2, y + 0.17), (4.2, 3.43), (0.4, 3.43)],
              fill=tint(LEAD, 0.5), color=LEAD, width=1.0)
    c.circle((x, y), 0.16, fill="#A16207", color=None)
    for a in range(45, 331, 45):
        if a % 360:
            u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
            c.arrow((x + 0.24 * u, y + 0.24 * v), (x + 0.95 * u, y + 0.95 * v), color=PROTON, width=0.9)
    for k, d in enumerate((3.0, 4.6, 6.2, 7.8)):
        alpha(c, x + d, y + (0.03 if k % 2 else -0.03), 0.13)
    c.arrow((x + 0.24, y), (10.5, y), color=PROTON, width=0.9)
    c.text((x, 0.75), "lead", pos="center")
    c.text((8.0, y + 0.2), "a beam of alpha particles", pos="above", gap=3)
    c.segment((x - 0.1, y + 0.16), (1.25, 2.85), color="ink", width=0.5)
    c.text((1.25, 2.85), "grain", pos="above", gap=1)
