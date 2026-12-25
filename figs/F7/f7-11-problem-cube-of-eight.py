"""F7, Chapter 11, fig:oct-problem-cube. Eight ligands on the corners of a cube."""

import math

from _f7_11 import EIGHT, axes, balls, cube, page, paint, sticks

from chb.figlib import WIDE, figure


@figure("f7-11-problem-cube-of-eight", size=(WIDE, 2.4), kind="structure",
        alt="A cube with a ball on each of its eight corners and the metal atom at the middle. Lines go from the metal to all eight balls. The axes x, y and z go through the middles of the faces.")
def cube8(c):
    page(c, WIDE, 2.4)
    v = (28, 20, 2.35, (5.4, 3.05))
    paint(axes(c, v, 1.05, off=0.18) + cube(c, v, 1 / math.sqrt(3)) + sticks(c, v, EIGHT, color="#CBD5E1") + balls(c, v, EIGHT, r=0.12))
