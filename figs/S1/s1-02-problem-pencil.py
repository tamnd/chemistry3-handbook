"""S1, Chapter 2, fig:mat-problem-pencil. Problem: a pencil is made of two materials."""

import numpy as np
from _s1 import INK, Art, box, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-02-problem-pencil", size=(FULL, 1.1), kind="drawing",
        alt="A long pencil, green on the outside. At its left end the wood with brown lines is cut to a point, and a dark grey tip looks out of the wood. A grey line runs away from the tip.")
def problem_pencil(c):
    page(c, FULL, 1.1)
    a = Art(c)
    a.shape(box(4.2, 0.75, 12.6, 2.05, 0.03), "#3E9B5B", "#1C4A35", 1.3)
    a.stroke([(4.3, 1.18), (12.5, 1.18)], "#1C4A35", 1.0, soft=False)
    a.stroke([(4.3, 1.62), (12.5, 1.62)], "#1C4A35", 1.0, soft=False)
    a.made(np.array([(4.25, 0.75), (4.05, 0.98), (4.25, 1.18), (4.0, 1.4), (4.25, 1.62), (4.05, 1.82), (4.25, 2.05), (1.9, 1.56), (1.9, 1.24)]), "wood", 0)
    a.shape(np.array([(1.9, 1.24), (1.9, 1.56), (1.0, 1.4)]), "#4A4F58", INK, 1.2)
    a.stroke([(0.2, 0.75), (0.45, 1.25), (0.6, 0.8), (0.8, 1.3), (1.0, 1.4)], "#4A4F58", 1.8)
