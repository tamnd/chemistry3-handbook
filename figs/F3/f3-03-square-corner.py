"""F3, Chapter 3, fig:sca-square-corner. Two scatters of 3 g and 4 g at a right angle give 5 g and not 7 g."""

import math

from _f3_03 import MEAN, READ, SPREAD, tint

from chb.figlib import WIDE, figure

A, B = 3, 4
assert math.hypot(A, B) == 5


@figure("f3-03-square-corner", size=(WIDE, 1.9), kind="drawing",
        alt="Left, a bar of 3 grams and a bar of 4 grams end to end, 7 grams long, with the words: both errors always on the "
            "same side. Right, a triangle with a right angle and the sides 3 grams and 4 grams. Its long side is 5 grams, with "
            "the words: neither knows of the other.")
def square_corner(c):
    y = 2.0
    for x0, n, colour in ((0, A, READ), (A, B, SPREAD)):
        c.polygon([(x0, y), (x0 + n, y), (x0 + n, y + 0.5), (x0, y + 0.5)], fill=tint(colour, 0.6), color=colour, width=0.8)
        c.text((x0 + n / 2, y + 0.25), f"{n} g", pos="center")
    c.segment((0.05, y - 0.35), (6.95, y - 0.35), color="ink", width=0.7)
    for x in (0.05, 6.95):
        c.segment((x, y - 0.47), (x, y - 0.23), color="ink", width=0.7)
    c.text((3.5, y - 0.8), "7 g", pos="center")
    c.text((3.5, -0.9), "always on the same side", pos="center", color="muted")
    x = 9.6
    c.segment((x, 0), (x + B, 0), color=SPREAD, width=1.8)
    c.segment((x, 0), (x, A), color=READ, width=1.8)
    c.segment((x, A), (x + B, 0), color=MEAN, width=1.8)
    c.path([(x + 0.3, 0), (x + 0.3, 0.3), (x, 0.3)], color="ink", width=0.6)
    c.text((x - 0.15, A / 2), "3 g", pos="left", gap=0, color=READ)
    c.text((x + B / 2, -0.3), "4 g", pos="center", color=SPREAD)
    c.text((x + B / 2 + 0.25, A / 2 + 0.3), "5 g", pos="right", gap=0, color=MEAN)
    c.text((x + B / 2, -0.9), "neither knows of the other", pos="center", color="muted")
