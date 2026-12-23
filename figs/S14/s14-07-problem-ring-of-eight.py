"""S14, Chapter 7, fig:rng-problem-ring-of-eight. The ring of eight on paper and the flat ring of six, at one scale."""

import math

from _s14 import page
from _s14_07 import CC, ring

from chb.figlib import WIDE, figure

K = 0.0088                                                             # cm for 1 pm
MEAN8 = (147.0 + 133.9) / 2


@figure("s14-07-problem-ring-of-eight", size=(WIDE, 1.75), kind="structure",
        alt="Left, a flat ring of eight corners with a double line at every second side and the formula C8H8. Right, a flat ring of six corners with a circle "
            "and the formula C6H6. The sides of both have almost the same length.")
def eight(c):
    page(c, WIDE, 1.75)
    ring(c, (3.0, 2.6), K * MEAN8 / (2 * math.sin(math.pi / 8)), n=8, double="a", start=112.5)
    ring(c, (7.9, 2.6), K * CC["C6H6"], circle=True)
    c.label((3.0, 0.4), r"\mathrm{C_8H_8}", pos="center")
    c.label((7.9, 0.4), r"\mathrm{C_6H_6}", pos="center")
