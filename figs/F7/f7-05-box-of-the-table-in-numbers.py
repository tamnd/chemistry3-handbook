"""F7, Chapter 5, fig:mtx-one-box. One box of the table of ammonia, and the same box in numbers."""

import numpy as np
from _f7 import MIRROR, TURN, page
from _f7_05 import DARK, TEX, TWO, matrix, square, then, tint

from chb.figlib import FULL, figure


@figure("f7-05-box-of-the-table-in-numbers", size=(FULL, 1.9), kind="drawing",
        alt="Left, a corner of the table of ammonia: the column C 3 and the row sigma 1 meet in a box with sigma 2. Right, the same in numbers: the matrix of sigma 1 times the matrix of C 3 is the matrix of sigma 2. The left factor is done second, the right factor first.")
def one_box(c):
    page(c, FULL, 1.9)
    q, r = "s1", "C3"
    x, y, w = 1.5, 1.35, 1.25
    square(c, (x, y), (x + w, y + w), color=DARK, fill=tint(MIRROR, 0.82), width=1.4)
    c.label((x + w / 2, y + w / 2), TEX[then(q, r)], pos="center", color=MIRROR)
    c.label((x + w / 2, y + w + 0.35), TEX[r], pos="center", color=TURN)
    c.label((x - 0.4, y + w / 2), TEX[q], pos="center", color=MIRROR)
    c.segment((x - 0.8, y + w), (x + w + 0.3, y + w), color=DARK, width=1.0)
    c.segment((x, y - 0.3), (x, y + w + 0.7), color=DARK, width=1.0)
    mid = y + w / 2
    for k, (name, color, words) in enumerate(((q, MIRROR, "second"), (r, TURN, "first"), (then(q, r), MIRROR, "the result"))):
        at = (5.15 + 3.35 * k, mid)
        matrix(c, at, TWO[name], cell=(0.92, 0.78))
        c.label((at[0], mid + 1.4), TEX[name], pos="center", color=color)
        c.text((at[0], mid - 1.4), words, size="small", tick=True)
        if k:
            c.label((at[0] - 1.68, mid), r"\cdot" if k == 1 else "=", pos="center")
    assert np.allclose(TWO[q] @ TWO[r], TWO["s2"])
