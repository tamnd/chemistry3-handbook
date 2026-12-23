"""S14, Chapter 9, fig:gec-check-which-line. Two molecules of ammonia and three lines with letters."""

import math

from _s14 import page
from _s14_09 import hold, sticks

from chb.figlib import WIDE, figure

NH3 = [("N", 0, 0)] + [("H", 1.15 * math.cos(math.radians(a)), 1.15 * math.sin(math.radians(a))) for a in (0, 120, 240)]

COLOURS = "real"


@figure("s14-09-check-which-line", size=(WIDE, 1.75), kind="structure",
        alt="Two molecules of ammonia side by side, each with N in the middle and three H. Letter a stands at a thick line from N to H in the left molecule, b at a row of dots from "
            "an H of the left molecule to the N of the right one, and c at a thick line from N to H in the right molecule.")
def which(c):
    page(c, WIDE, 1.75)
    left = sticks(c, (3.0, 2.2), NH3, ((0, 1), (0, 2), (0, 3)), r={"H": 0.24, "N": 0.32})
    right = sticks(c, (6.9, 2.2), NH3, ((0, 1), (0, 2), (0, 3)), r={"H": 0.24, "N": 0.32})
    hold(c, (left[1][0] + 0.36, 2.2), (right[0][0] - 0.45, 2.2))
    for (x, y), w in (((2.85, 3.05), "a"), ((5.35, 2.55), "b"), ((7.5, 2.55), "c")):
        c.label((x, y), rf"\mathbf{{{w}}}", pos="center", color="#B45309")
