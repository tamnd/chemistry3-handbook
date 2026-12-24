"""F7, Chapter 8, fig:wig-problem-ethene. One vibration of ethene in a box, with all arrows along x."""

import numpy as np
from _f7 import page
from _f7_01 import box
from _f7_08 import ETHENE, X, Y, Z, ball_and_stick, spot3

from chb.figlib import FULL, figure


@figure("f7-08-problem-ethene-in-a-box", size=(FULL, 2.8), kind="drawing",
        alt="Ethene in the frame of a box with the axes x, y and z. The molecule lies in the plane of y and z, with both carbon atoms on the upright axis z. The four hydrogen atoms have arrows along x toward the reader, and the two carbon atoms have shorter arrows the other way.")
def in_a_box(c):
    page(c, FULL, 2.8)
    v = (38, 20, 1.45, (6.2, 3.45))
    u = np.array([[-0.55, 0, 0]] * 2 + [[1.0, 0, 0]] * 4)
    # in the box the coordinates are those of the page: to the right y, upward z, to the reader x
    box(c, (1.35, 1.55, 0.95), v, faces=False)
    ball_and_stick(c, v, "CCHHHH", ETHENE, [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5)], u, 1.35, size=1.1, width=2.0)
    o = (11.0, 1.4)
    for way, word, color in zip(np.eye(3), "xyz", (X, Y, Z), strict=True):
        tip = spot3(1.0 * way, (*v[:2], 1.3, o))[0]
        end = spot3(1.22 * way, (*v[:2], 1.3, o))[0]
        c.arrow(o, tip, color=color, width=1.8)
        c.label(end, word, pos="center", color=color)
    assert {tuple(p[:1]) for p in ETHENE} == {(0,)}
