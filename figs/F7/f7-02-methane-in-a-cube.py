"""F7, Chapter 2, fig:knd-methane-cube. Methane in a cube, with the axes of order three and with the axes through the faces."""

import math

import numpy as np
from _f7 import IMPROPER, TURN, axis, page
from _f7_01 import MARKED, box, methane
from _f7_02 import fits, half_turn

from chb.figlib import FULL, figure


@figure("f7-02-methane-in-a-cube", size=(FULL, 2.6), kind="molecule-3d",
        alt="The same molecule of methane in two cubes. Four of the eight corners hold a hydrogen atom, the four others are empty rings. Left: four blue axes with triangles, each through one hydrogen atom and the free corner opposite. Right: three axes through the middles of the faces, each with a filled blue lens at one end and an open green square at the other.")
def two(c):
    page(c, FULL, 2.6)
    free = [tuple(-t for t in p) for p in MARKED]
    for k, x in enumerate((3.4, 10.05)):
        v = (24, 20, 1.12, (x, 3.45))
        more = methane(c, v, MARKED, ghosts=free)
        if k == 0:
            for p in MARKED:
                more += axis(c, p, 3, *v, half=math.sqrt(3) + 0.75)
        else:
            for p in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                assert fits(MARKED, half_turn(p))
                more += axis(c, p, 2, *v, half=1.75)
                more += [part for part in axis(c, tuple(-t for t in p), 4, *v, half=1.75, improper=True)[-1:]]
        box(c, (1, 1, 1), v, faces=False, more=more)
        if k == 0:
            c.label((x - 1.7, 0.4), "8C_3", pos="center", color=TURN)
            c.text((x + 0.35, 0.4), "through the corners", size="footnotesize")
        else:
            c.label((x - 2.3, 0.4), "3C_2", pos="center", color=TURN)
            c.label((x - 1.3, 0.4), "6S_4", pos="center", color=IMPROPER)
            c.text((x + 0.65, 0.4), "through the faces", size="footnotesize")
    c.segment((6.73, 0.2), (6.73, 6.4), color="light", width=0.7)
    quarter = np.array([[0, 0, 1], [0, -1, 0], [-1, 0, 0]])                       # a quarter turn about y with the mirror across it
    assert fits(MARKED, quarter) and not fits(MARKED, -np.eye(3))
