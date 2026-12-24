"""F7, Chapter 3, fig:fbd-flaps. The paper with four flaps, tested with three mirrors and with the inversion."""

import numpy as np
from _f7 import plane
from _f7_02 import X, Y, mirror
from _f7_03 import E3, INVERSION, cross, lost, page, sheet

from chb.figlib import FULL, figure

EDGE = (1, 0, 1)                                                    # the normal of a mirror through two corners
TESTS = [("through the middles of two sides", mirror(X), X), ("through two corners", mirror(EDGE), EDGE), ("the plane of the paper", mirror(Y), Y), ("the inversion", -E3, None)]


@figure("f7-03-four-flaps-model", size=(FULL, 3.6), kind="molecule-3d",
        alt="Four pictures of the same square paper with four narrow flaps, folded up, down, up, down. In the first two an upright mirror cuts the paper, in the third the mirror lies in the paper, and in the last a red ring marks the centre. Red broken outlines show where each test puts the flaps. In all four tests they fall on empty places, and each picture has a red cross.")
def test(c):
    page(c, FULL, 3.6)
    for k, (words, matrix, normal) in enumerate(TESTS):
        x, y = 3.35 + 6.75 * (k % 2), 7.05 - 4.6 * (k // 2)
        v = (24, 24, 1.15, (x, y))
        ghosts = lost(matrix)
        assert len(ghosts) == 4                                                # no flap finds a partner
        parts = plane(c, normal, *v, half=1.2 if normal != Y else 1.4) if normal else []
        front = [p for p in parts if p[0] >= 0 and normal != Y]
        for _, draw in sorted((p for p in parts if p not in front), key=lambda p: p[0]):
            draw()
        sheet(c, v, ghost=ghosts)
        for _, draw in sorted(front, key=lambda p: p[0]):
            draw()
        if normal is None:
            c.circle((x, y), 0.13, color=INVERSION, fill="white", width=1.8)
        c.text((x, y - 2.08), words, size="small")
        cross(c, (x + 2.75, y + 1.2), 0.18)
    c.segment((6.73, 0.4), (6.73, 8.8), color="light", width=0.8)
    c.segment((0.5, 4.7), (12.96, 4.7), color="light", width=0.8)
    assert np.allclose(mirror(EDGE) @ mirror(EDGE), E3)
