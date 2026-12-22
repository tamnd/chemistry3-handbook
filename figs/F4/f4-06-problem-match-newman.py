"""F4, Chapter 6, fig:dep-problem-newman. Four skeletons of butane and four circles, to be matched."""

import math

import numpy as np
from _f4_06 import SPOKE, STEP, B, bond, eye, page

from chb.figlib import FULL, figure, molecules

SKELETONS = ((60, "w"), (180, "-"), (300, "h"), (0, "-"))           # the turn angles of the skeletons 1 to 4
CIRCLES = (0, 300, 60, 180)                                         # and of the circles A to D


@figure("f4-06-problem-match-newman", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Above, four skeletons of butane with the middle bond level and the left end up. In 1 the right end points up on a "
            "full wedge, in 2 down in the page, in 3 up on a broken wedge, in 4 up in the page. Below, four circles A to D for "
            "butane with the front CH3 at twelve o'clock and the back one at twelve, ten, two and six o'clock.")
def problem_match_newman(c):
    page(c, FULL, 2.7, low=0.0)
    s = 0.72
    for k, (angle, kind) in enumerate(SKELETONS):
        o = np.array([1.75 + 3.33 * k, 5.35])
        left, right = o - (s * B / 2, 0), o + (s * B / 2, 0)
        c.path([left + s * np.array([-STEP, SPOKE]), left, right], width=1.2)
        up = SPOKE * (0.72 if kind != "-" else math.cos(math.radians(angle)))
        bond(c, right, right + s * np.array([1.2 * STEP if kind != "-" else STEP, up]), kind, line=1.2)
        if k == 0:
            eye(c, left - (0.75, 0), s=0.2)
        c.text(o + (-1.35, 1.0), str(k + 1))
        o = np.array([1.75 + 3.33 * k, 1.75])
        molecules.newman(c, molecules.structure("structures/butane.yaml"), (2, 3), (1, 4), CIRCLES[k], at=tuple(o), r=0.42, highlight=(1, 4))
        c.text(o + (-1.35, 1.0), "ABCD"[k])
