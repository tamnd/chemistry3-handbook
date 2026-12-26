"""O3, Chapter 13: many balls at the fork."""

import math

from _o3_13 import DEEP, IN, INK, OUT, Land, balls, fallen, fork, page, words
from chb.figlib import FULL, figure


@figure("o3-13-many-balls-at-the-fork", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Two maps with the fork, each with the ways of fifty balls from the pass. Left: the balls start straight, 25 end in "
            "the left valley and 25 in the right one. Right: they start with a slant of 38 degrees to the left, and 39 end in the "
            "left valley and 11 in the right one.")
def many_balls_at_the_fork(c):
    page(c, FULL, 2.55)
    for k, slant in enumerate((0, 38)):
        x = 0.2 + 6.65 * k
        m = Land(c, fork, (-0.6, 3.05), (-1.3, 1.3), (x, 0.95, 5.3, 4.3), DEEP, n=60, line=0.3)
        left = 0
        for v in balls.starts(50, 298.15, slant):
            pts, side = fallen(*v)
            left += side == "left"
            c.path([m(*p) for p in pts if m.inside(*p)], color=IN if side == "left" else OUT, width=0.55, dash="solid" if side == "left" else "dashed")
        assert left == (25, 39)[k]
        m.cross(0, 0, 0.1)
        t = math.radians(slant)
        c.arrow(m(-0.5, -0.5 * math.tan(t) * 0.6), m(-0.08, -0.08 * math.tan(t) * 0.6), color=INK, width=1.6)
        words(c, x + 5.4, m(0, 0.89)[1], str(left), IN, pos="right")
        words(c, x + 5.4, m(0, -0.89)[1], str(50 - left), OUT, pos="right")
        words(c, x + 2.65, 5.65, ("straight", "with a slant of 38°")[k])
    words(c, 6.73, 0.45, "full lines: left valley, dashed lines: right valley; the same map. Model.", "mutedtext")
