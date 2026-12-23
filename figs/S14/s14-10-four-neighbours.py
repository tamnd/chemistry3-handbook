"""S14, Chapter 10, fig:ice-four-neighbours. A molecule of ice with its four neighbours."""

import itertools
import math

import numpy as np
from _s14 import LONE, MARK, page
from _s14_10 import five, in_space

from chb.figlib import FULL, figure, models

M = five()
LINKS = [(M[0][1], M[1][0]), (M[0][2], M[2][0]), (M[3][1], M[0][0]), (M[4][1], M[0][0])]
for _h, _o in LINKS:
    assert abs(float(np.linalg.norm(_h - _o)) - 1.80) < 0.001
for _a, _b in itertools.combinations([m[0] for m in M[1:]], 2):
    assert abs(math.degrees(math.acos(float(_a @ _b) / 2.76 ** 2)) - 109.47) < 0.01
# seen from a side where no ball hides another
VIEW = {"turn": 284, "tilt": 14, "at": (6.4, 3.75), "scale": 1.1}


@figure("s14-10-four-neighbours", size=(FULL, 3.1), kind="molecule-3d",
        alt="Five molecules of water as balls and sticks. From the middle molecule dotted lines go to four others, which stand at the corners of a tetrahedron. Two lines start "
            "at its own H, and two end at its O.")
def neighbours(c):
    page(c, FULL, 3.1)
    in_space(c, M, LINKS, VIEW["turn"], VIEW["tilt"], VIEW["scale"], VIEW["at"], dot=0.05, k=1.05)
    put = lambda p: models._place(np.asarray(p, float), **VIEW)[0]  # noqa: E731
    for m, words, colour in ((M[1], "takes", MARK), (M[2], "takes", MARK), (M[3], "gives", LONE), (M[4], "gives", LONE)):
        p, o = put(m[0]), put(M[0][0])
        s = 1 if p[0] > o[0] else -1
        c.text((p[0] + s * 1.8, p[1] + (0.1 if p[1] > o[1] else -0.1)), words, pos="right" if s > 0 else "left", gap=0, size="small", color=colour)
    c.text((0.25, 7.45), "The middle molecule gives two H", pos="right", gap=0, size="small", color=MARK)
    c.text((0.25, 7.0), "and takes two.", pos="right", gap=0, size="small", color=LONE)
