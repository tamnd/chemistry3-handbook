"""F7, Chapter 8, fig:wig-straight. Carbon dioxide and a turn about each of its three axes."""

import math

from _f7 import TURN, page
from _f7_08 import RIGHT, SHAKE, WRONG, ball_and_stick, cross, dot_or_cross, hook

from chb.figlib import FULL, figure

LINE = [(0, 0, 0), (0, -1.16, 0), (0, 1.16, 0)]


@figure("f7-08-straight-molecule-turns-twice", size=(FULL, 2.1), kind="drawing",
        alt="Carbon dioxide three times, each time as a straight line of three balls. First the axis is upright: one oxygen atom comes toward the reader and the other one goes away. Then the axis points at the reader and is a ring around the carbon atom: one oxygen atom goes up and the other one down. Last the axis is the line of the molecule itself: a bent arrow goes round it, no atom moves, and there is a cross.")
def straight(c):
    page(c, FULL, 2.1)
    for k, words in enumerate(("moves two atoms", "moves two atoms", "moves nothing")):
        at = (2.3 + 4.45 * k, 3.0)
        v = (0, 0, 1.1, at)
        if k == 0:
            c.segment((at[0], 1.5), (at[0], 4.5), color=TURN, width=1.2)
        if k == 2:
            c.segment((at[0] - 1.95, 3.0), (at[0] + 1.95, 3.0), color=TURN, width=1.2)
        ball_and_stick(c, v, "COO", LINE, [(0, 1), (0, 2)])
        if k == 0:
            dot_or_cross(c, (at[0] - 1.28, 3.6), True, r=0.17)
            dot_or_cross(c, (at[0] + 1.28, 3.6), False, r=0.17)
        if k == 1:
            c.circle(at, 0.42, color=TURN, width=1.6)
            c.text((at[0], 3.75), "axis", size="small", color=TURN)
            c.arrow((at[0] + 1.28, 3.3), (at[0] + 1.28, 4.15), color=SHAKE, width=1.8)
            c.arrow((at[0] - 1.28, 2.7), (at[0] - 1.28, 1.85), color=SHAKE, width=1.8)
        if k == 2:
            bow = [math.radians(100 + 12 * i) for i in range(25)]
            c.path([(at[0] + 1.8 + 0.15 * math.cos(a), 3.0 + 0.45 * math.sin(a)) for a in bow], color=TURN, width=1.5, arrow="->")
        (hook if k < 2 else cross)(c, (at[0] - 1.55, 0.6))
        c.text((at[0] + 0.15, 0.6), words, size="small", color=RIGHT if k < 2 else WRONG)
