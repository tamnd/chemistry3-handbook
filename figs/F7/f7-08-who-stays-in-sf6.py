"""F7, Chapter 8, fig:wig-stay-sf6. Sulfur hexafluoride under one move of four classes, with rings around the atoms that stay."""

import math

import numpy as np
from _f7 import axis, colour, move, page, plane
from _f7_08 import CLASS, HEAD, RIGHT, SIXFOLD, act, ball_and_stick, in_model

from chb.figlib import FULL, figure

SHOWN = ((3, (0, 0, 1)), (2, (0, 1, 1)), (9, (0, 0, 1)), (7, (0, 1, -1)))


@figure("f7-08-who-stays-in-sf6", size=(FULL, 2.2), kind="drawing",
        alt="Sulfur hexafluoride four times, with green rings around the atoms that stay. The axis C4 goes through two fluorine atoms: 3 stay. The axis C2 with one line goes between fluorine atoms: 1 stays. The mirror sigma h holds four fluorine atoms: 5 stay. The mirror sigma d stands between four of them and holds two: 3 stay.")
def stay(c):
    page(c, FULL, 2.2)
    for k, (j, way) in enumerate(SHOWN):
        x, name = 1.75 + 3.33 * k, HEAD["Oh"][j][1]
        v = (24, 17, 0.72, (x, 2.95))
        n = np.array(way) / math.sqrt(sum(q * q for q in way))
        if name[0] == "C":
            m = next(q for q in CLASS["Oh"][j] if np.allclose(np.array(q) @ n, n))
            more = axis(c, in_model(way), int(name[1]), *v, half=2.35)
        else:
            m = next(q for q in CLASS["Oh"][j] if np.allclose(np.array(q) @ n, -n) and round(np.trace(np.array(q))) == 1)
            more = plane(c, in_model(way), *v, half=1.75, up=(1, 0, 0))
        ring = [i for i, p in enumerate(SIXFOLD) if math.dist(act(m, p), p) < 1e-6]
        ball_and_stick(c, v, ("S", *"FFFFFF"), SIXFOLD, [(0, i) for i in range(1, 7)], ring=ring, more=more)
        c.label((x, 5.25), move(name), pos="center", color=colour(name))
        c.text((x, 0.4), f"{len(ring)} stay" if len(ring) > 1 else "1 stays", color=RIGHT, tick=True)
        assert len(ring) == (3, 1, 5, 3)[k]
