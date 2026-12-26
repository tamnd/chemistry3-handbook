"""F7, Chapter 3, fig:fbd-lab-mirror. Sheet A in front of an upright mirror, and its picture."""

import numpy as np
from _f7 import _spot
from _f7_03 import DARK, page, sheet

from chb.figlib import WIDE, figure

BEHIND = np.diag([1.0, 1.0, -1.0])                                       # the upright mirror stands behind the sheet


@figure("f7-03-lab-mirror-by-the-model", size=(WIDE, 3.2), kind="apparatus",
        alt="A square paper with four flaps lies in front of an upright mirror with taped edges. The paper has its flaps up, down, up, down, and the flap of the side toward you sits at the right corner of its side. In the mirror stands the picture. There each flap sits at the left end of its side, when you look at the side from outside.")
def glass(c):
    page(c, WIDE, 3.2)
    turn, tilt, scale, at = 14, 33, 1.3, (4.7, 3.95)
    spot = lambda p: _spot(p, turn, tilt, scale, at)[0]
    frame = [(-2.1, -0.75, 0), (2.1, -0.75, 0), (2.1, 2.25, 0), (-2.1, 2.25, 0)]
    c.path([spot(p) for p in frame], closed=True, color=DARK, fill="#F1F5F9", width=3.0)
    near = np.array([0, 0, 1.75])
    sheet(c, (turn, tilt, scale, spot(BEHIND @ near)), move=BEHIND, fill="#F8FAFC", dark="#E2E8F0")
    sheet(c, (turn, tilt, scale, spot(near)))
    p = spot(near)
    c.text((p[0] + 2.65, p[1] - 0.55), "sheet A", size="small")
    q = spot((2.1, 0.7, 0))
    c.text((q[0] + 0.25, q[1]), "mirror", size="small", color="muted", pos="right", gap=0)
