"""F1, Chapter 8, fig:vec-cell-volume. The volume of a leaning box is the floor times the upright height."""

import itertools

import numpy as np
from _f1_08 import FIRST, SECOND, SUM, Stage

from chb.figlib import WIDE, figure, tint

A, B, C = np.array([3.0, 0, 0]), np.array([0.7, 0, -2.2]), np.array([0.9, 2.3, -0.3])
NORMAL = np.cross(A, B)
assert NORMAL[0] == 0 == NORMAL[2] and NORMAL[1] > 0       # straight up
assert abs(NORMAL @ C - NORMAL[1] * C[1]) < 1e-12


@figure("f1-08-cell-volume", size=(WIDE, 2.6), kind="drawing",
        alt="A box whose edge c leans to the right. The floor between the edges a and b is grey. The arrow a times b stands upright on "
            "the floor. The dashed height h goes from the upper corner straight down to the floor and is shorter than c.")
def cell_volume(c):
    s = Stage(c, turn=-22, tilt=20, scale=1.25)
    o = np.zeros(3)
    s.face([o, A, A + B, B], fill=tint("#6B7280", 0.75), lift=-9)
    for i, j, k in itertools.product((0, 1), repeat=3):
        here = i * A + j * B + k * C
        for step, used in ((A, i), (B, j), (C, k)):
            if not used and not (i == j == k == 0):
                s.line(here, here + step, color="muted", width=0.9)
    s.arrow(o, A, color=FIRST, lift=1)
    s.arrow(o, B, color=SECOND, lift=1)
    s.arrow(o, C, color="ink", lift=1)
    s.arrow(o, 0.46 * NORMAL, color=SUM, width=2.2, lift=1)
    foot = np.array([C[0], 0, C[2]])
    s.line(C, foot, color=SUM, width=1.4, dash="dashed", lift=2)
    s.show()
    c.right_angle(s.at(foot), s.at(C), s.at(foot + 0.5 * A), s=5)
    c.label(s.at(0.6 * A), r"\mathbf{a}", pos="below", gap=5, color=FIRST)
    c.label(s.at(B), r"\mathbf{b}", pos="below right", gap=8, color=SECOND)
    c.label(s.at(0.6 * C), r"\mathbf{c}", pos="left", gap=5)
    c.label(s.at((C * 0.4 + foot * 0.6)), "h", pos="right", gap=4, color=SUM)
    c.label(s.at(0.46 * NORMAL), r"\mathbf{a}\times\mathbf{b}", pos="left", gap=5, color=SUM)
