"""F1, Chapter 10, fig:wav-complex-plane. The number 3 + 2i as an arrow."""

import math

import numpy as np

from _f1_10 import FIRST, HEAVY, SECOND, SUM

from chb.figlib import WIDE, figure

ANGLE = math.atan2(2, 3)
assert round(math.hypot(3, 2), 2) == 3.61 and round(math.degrees(ANGLE), 1) == 33.7


@figure("f1-10-complex-plane", size=(WIDE, 2.7), kind="drawing",
        alt="Squared paper with a level axis and an upright axis marked i, 2i and 3i. An arrow goes from 0 to three to the right and two up. Its "
            "length 3.61 and its angle 33.7 degrees are marked, and so are the two parts 3 and 2.")
def complex_plane(c):
    c.grid(-1, 5, -1, 3, step=1, color="light")
    c.path([(-1.1, 0), (5.3, 0)], width=0.6, arrow="->")
    c.path([(0, -1.1), (0, 3.3)], width=0.6, arrow="->")
    for x in (1, 2, 4):
        c.text((x, 0), str(x), pos="below", gap=4, tick=True)
    for y, w in ((1, "i"), (2, "2i"), (3, "3i")):
        c.text((0, y), w, pos="left", gap=4, tick=True)
    c.segment((0, 0), (3, 0), color=FIRST, width=2.4)
    c.segment((3, 0), (3, 2), color=SECOND, width=2.4)
    c.arrow((0, 0), (3, 2), color=SUM, width=HEAVY + 0.4)
    c.path([1.1 * np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0.04, ANGLE - 0.06, 20)], width=0.7, arrow="->")
    c.text((1.2, 0.36), "33.7°", pos="right", gap=0)
    c.text((1.5, 1.05), "3.61", pos="above left", gap=2, color=SUM)
    c.text((3, 2), "3 + 2i", pos="above right", gap=4, color=SUM)
    c.text((2.6, 0), "real part 3", pos="below", gap=16, color=FIRST)
    c.text((3, 1), "imaginary part 2", pos="right", gap=5, color=SECOND)
    c.view(-1.2, 6.0, -1.2, 3.5)
