"""F7, Chapter 3, fig:fbd-s4. The paper, its picture in a flat mirror, and the picture after a quarter turn."""

import numpy as np
from _f7 import _spot, mark
from _f7_03 import DARK, E3, FLAT, MIRROR, TURN, flaps, hook, lost, page, sheet, spin

from chb.figlib import FULL, figure

STEPS = [("the paper", E3, 0), ("its picture", FLAT, 0), ("the picture, turned", spin(90) @ FLAT, 0)]


@figure("f7-03-s4-covers-itself", size=(FULL, 2.7), kind="molecule-3d",
        alt="Three pictures of a square paper with four flaps. Left the paper with its flaps up, down, up, down. In the middle its picture in a flat mirror: each upper flap is now a lower one. Right this picture after a quarter turn about the upright axis: it is the same as the paper at the left. A red dot stays on the same flap in all three pictures.")
def covers(c):
    page(c, FULL, 2.7)
    assert not lost(STEPS[2][1]) and len(lost(FLAT)) == 4 and len(lost(spin(90))) == 4
    for k, (words, matrix, dot) in enumerate(STEPS):
        x = 2.3 + 4.43 * k
        v = (24, 22, 1.12, (x, 3.75))
        up = [corners for corners, sign, _ in flaps() if sign]
        assert len(up) == 4
        foot, middle, head = (_spot((0, h, 0), *v)[0] for h in (-1.35, 0, 1.35))
        if k == 2:
            c.segment(foot, middle, color=TURN, width=1.6)
        sheet(c, v, move=matrix, dot=dot)
        if k == 2:
            c.segment(middle, head, color=TURN, width=1.6)
            mark(c, (head[0], head[1] + 0.16), 4)
        c.text((x, 1.25), words, size="small", color=DARK)
    c.arrow((4.0, 5.55), (5.0, 5.55), color=MIRROR, width=1.8)
    c.text((4.5, 6.15), "flat mirror", size="small", color=MIRROR)
    c.arrow((8.43, 5.55), (9.43, 5.55), color=TURN, width=1.8)
    c.text((8.93, 6.15), "quarter turn", size="small", color=TURN)
    hook(c, (4.9, 0.45), 0.18)
    c.text((5.25, 0.45), "the last one is the first one", pos="right", gap=0, size="small")
    assert np.allclose(np.linalg.det(STEPS[2][1]), -1)
