"""F1, Chapter 10, fig:wav-multiply-turns. The product of 2 + i and 1 + i as two similar triangles."""

import cmath
import math

import numpy as np

from _f1_10 import FIRST, HEAVY, SECOND, SUM

from chb.figlib import FULL, figure

W, Z = 2 + 1j, 1 + 1j
assert W * Z == 1 + 3j and [round(math.degrees(cmath.phase(x)), 1) for x in (W, Z, W * Z)] == [26.6, 45.0, 71.6]
assert abs(abs(W * Z) - math.sqrt(10)) < 1e-12


def p(z):
    return np.array([z.real, z.imag])


@figure("f1-10-multiply-turns", size=(FULL, 2.9), panels=2, kind="drawing",
        alt="Left: on squared paper a right-angled triangle, two to the right and one up, with the arrow z1 as its long side at 26.6 degrees. "
            "Right: the arrow z2 goes to 1, 1. Twice z2 leads to 2, 2, and from there i z2 leads at a right angle to 1, 3. The arrow to 1, 3 is "
            "z1 z2, at 71.6 degrees.")
def multiply_turns(left, right):
    for c in (left, right):
        c.fixed = 1.0
        c.grid(-1, 3, 0, 3, step=1, color="light")
        c.path([(-1.1, 0), (3.3, 0)], width=0.6, arrow="->")
        c.path([(0, -0.1), (0, 3.4)], width=0.6, arrow="->")
        for x in (1, 2, 3):
            c.text((x, 0), str(x), pos="below", gap=4, tick=True)
        for y, w in ((1, "i"), (2, "2i"), (3, "3i")):
            c.text((0, y), w, pos="left", gap=4, tick=True)
        c.view(-1.2, 3.5, -0.45, 3.5)
    left.arrow((0, 0), (2, 0), color=FIRST, width=HEAVY)
    left.arrow((2, 0), (2, 1), color=SECOND, width=HEAVY)
    left.arrow((0, 0), p(W), color=SUM, width=HEAVY + 0.4)
    left.right_angle((2, 0), (0, 0), (2, 1))
    left.label((1.0, 0.5), "z_1", pos="above left", gap=2, color=SUM)
    left.text((0.85, 0.2), "26.6°", pos="right", gap=0)
    left.caption = "the first number, 2 + i"
    right.arrow((0, 0), p(2 * Z), color=FIRST, width=HEAVY)
    right.arrow(p(2 * Z), p(W * Z), color=SECOND, width=HEAVY)
    right.arrow((0, 0), p(W * Z), color=SUM, width=HEAVY + 0.4)
    right.point(p(Z), color=FIRST, r=2.6)
    right.right_angle(p(2 * Z), (0, 0), p(W * Z))
    right.label(p(Z), "z_2", pos="below right", gap=3, color=FIRST)
    right.label((1.55, 1.55), "2z_2", pos="below right", gap=3, color=FIRST)
    right.label((1.5, 2.5), r"\mathrm{i}z_2", pos="above right", gap=3, color=SECOND)
    right.label((0.62, 1.86), "z_1z_2", pos="right", gap=5, color=SUM)
    right.caption = "the product with 1 + i"
