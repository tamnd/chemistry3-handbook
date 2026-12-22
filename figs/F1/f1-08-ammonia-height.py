"""F1, Chapter 8, fig:vec-ammonia-height. The upright arrow on the plane of three hydrogen atoms, and the shadow of a bond on it."""

import numpy as np
from _f1_08 import FIRST, SECOND, SUM, Stage

from chb.figlib import FULL, figure, molecules, tint
from chb.figlib import models

N, *H = (np.array(p) for p in models.mo.solid(molecules.structure("structures/ammonia.yaml"))[1])
A, B = H[1] - H[0], H[2] - H[0]
CROSS = np.cross(A, B)
assert abs(CROSS[0]) < 1e-9 and abs(CROSS[2]) < 1e-9 and round(float(CROSS[1]), 4) == 2.2846
assert round(float((H[0] - N) @ CROSS / np.linalg.norm(CROSS)), 4) == -0.3816


@figure("f1-08-ammonia-height", size=(FULL, 2.6), panels=2, kind="molecule-3d",
        alt="Left: the triangle of the three hydrogen atoms of ammonia with the arrows a and b along two of its sides, and an upright "
            "arrow a times b. Right: the nitrogen above the triangle, a bond to a hydrogen, and its shadow on the upright line, 0.382 "
            "angstrom long.")
def ammonia_height(left, right):
    middle = sum(H) / 3
    for c in (left, right):
        s = Stage(c, turn=35 if c is left else 75, tilt=17, scale=1.9)
        s.face(H, fill=tint("#6B7280", 0.82), color="muted", width=0.7, lift=-9)
        if c is left:
            s.arrow(H[0], H[1], end=0.3, color=FIRST)
            s.arrow(H[0], H[2], end=0.3, color=SECOND)
            s.arrow(H[0], H[0] + 0.45 * CROSS, color=SUM, width=2.2)
        else:
            for h in H:
                s.line(N, h, color="ink", width=2.2 if h is not H[0] else 1.0, lift=-1)
            s.arrow(N, H[0], start=0.34, end=0.3, color=FIRST, lift=0.5)
            s.line(H[0], middle, color="muted", width=0.9, dash="dashed")
            s.line(middle, N, color=SUM, width=3.6, lift=0.2)
        for h in H:
            s.ball(h, "H", 0.27, lift=0.3)
        if c is right:
            s.ball(N, "N", 0.36, lift=0.3)
        s.show()
        if c is left:
            c.label(s.at(H[0] + 0.45 * CROSS), r"\mathbf{a}\times\mathbf{b}", pos="right", gap=5, color=SUM)
            c.label(s.at(H[0] + 0.55 * A), r"\mathbf{a}", pos="below", gap=5, color=FIRST)
            c.label(s.at(H[0] + 0.62 * B), r"\mathbf{b}", pos="above", gap=5, color=SECOND)
        else:
            c.text(s.at(middle + [0, 0.06, 0]), "0.382 Å", pos="right", gap=5, color=SUM)
        c.view(-2.45, 2.2, -1.6, 1.5)
        c.caption = "two arrows in the plane, one upright" if c is left else "the shadow of a bond"
