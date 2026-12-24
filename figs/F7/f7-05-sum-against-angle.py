"""F7, Chapter 5, fig:mtx-sum-angle. The sum of the diagonal for turns and for turns with a mirror."""

import math

import numpy as np
from _f7 import IMPROPER, INVERSION, MIRROR, TURN, page
from _f7_05 import improper, turn

from chb.figlib import FULL, figure

TURNS = ((0, "E", 0.0), (60, "C_6", 0), (90, "C_4", 0), (120, "C_3", 0), (180, "C_2", 0))
OTHERS = ((0, r"\sigma", MIRROR), (60, "S_6", IMPROPER), (90, "S_4", IMPROPER), (120, "S_3", IMPROPER), (180, "i", INVERSION))


@figure("f7-05-sum-against-angle", size=(FULL, 3.0), kind="graph",
        alt="A graph. Across, the angle of the turn from 0 to 180 degrees. Up, the sum of the diagonal from minus 3 to 3. A solid blue curve falls from 3 to minus 1, with the points E at 3, C 6 at 2, C 4 at 1, C 3 at 0 and C 2 at minus 1. A broken green curve lies 2 lower, with the points sigma at 1, S 3 at minus 2, S 4 at minus 1, S 6 at 0 and i at minus 3.")
def curves(c):
    page(c, FULL, 3.0)
    x0, y0, wide, high = 1.7, 4.05, 10.4, 0.95

    def at(angle, value):
        return x0 + wide * angle / 180, y0 + high * value

    for v in range(-3, 4):
        c.segment(at(0, v), at(180, v), color="light" if v else "ink", width=0.7 if v else 1.0)
        c.label((x0 - 0.2, at(0, v)[1]), str(v), pos="left", gap=0, size="small")
    for a in range(0, 181, 30):
        c.segment((at(a, -3)[0], at(0, -3)[1]), (at(a, -3)[0], at(0, -3)[1] - 0.1), width=0.9)
        c.label((at(a, -3)[0], at(0, -3)[1] - 0.32), str(a), pos="center", size="small")
    c.segment(at(0, -3), at(0, 3), width=1.0)
    c.segment(at(0, -3), at(180, -3), width=1.0)
    c.text((x0 + wide / 2, 0.32), "angle of the turn in degrees", size="small")
    c.text((x0 + 0.9, 7.3), "sum of the diagonal", size="small", pos="right")
    grid = np.linspace(0, 180, 91)
    c.path([at(a, 2 * math.cos(math.radians(a)) + 1) for a in grid], color=TURN, width=1.9)
    c.path([at(a, 2 * math.cos(math.radians(a)) - 1) for a in grid], color=IMPROPER, width=1.9, dash="dashed")
    for a, word, _ in TURNS:
        v = 2 * math.cos(math.radians(a)) + 1
        assert abs(v - np.trace(np.array(turn(360 // a if a else 1)))) < 1e-6
        c.circle(at(a, v), 0.09, color=TURN, fill=TURN)
        c.label((at(a, v)[0] + 0.3, at(a, v)[1] + 0.26), word, pos="center", size="small", color=TURN)
    for a, word, color in OTHERS:                                                # an S6 turns by 60 degrees and then has the mirror
        v = 2 * math.cos(math.radians(a)) - 1
        assert abs(v - np.trace(np.array(improper(360 // a if a else 1)))) < 1e-6
        c.circle(at(a, v), 0.09, color=color, fill="white", width=1.5)
        c.label((at(a, v)[0] + 0.3, at(a, v)[1] + 0.26), word, pos="center", size="small", color=color)
