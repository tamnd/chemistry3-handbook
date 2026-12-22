"""P1, Chapter 11, fig:sha-problem-fold. A flat cross of four points on a ball, and the same cross folded, for a problem."""

import numpy as np
from _p1_11f import cross

from chb.figlib import WIDE, domains, figure, models


@figure("p1-11-problem-fold", size=(WIDE, 2.0), panels=2, share=False, kind="molecule-3d",
        alt="Left an atom A with four X in one plane, at the corners of a square. Right the same four X after a fold: two "
            "opposite ones stand an angle phi above the plane, the two others as far below it.")
def problem_fold(a, b):
    view = {"turn": 32, "tilt": 16, "scale": 0.85}
    for c, fold, words in ((a, 0, "flat"), (b, 22, "folded")):
        domains.groups(c, 4, places=cross(fold), **view)
        c.caption = words
    zero = np.zeros(3)
    for k, v in enumerate(cross(0)):                        # the old directions, and the angle of the fold
        p, q = (models._place(s * v, at=(0, 0), **view)[0] for s in (0.4, 1.95))
        b.segment(p, q, color="muted", width=0.6, dash="dashed", layer=0)
        if k in (0, 2):
            w = cross(22)[k]
            arc = [models._place(1.75 * (np.cos(t) * v + np.sin(t) * np.sign(w[1]) * np.array([0, 1, 0])), at=(0, 0), **view)[0]
                   for t in np.linspace(0, np.radians(22), 12)]
            b.path(arc, color="accent", width=1.0)
            b.label(arc[6], r"\varphi", pos="right", color="accent", gap=2)
    assert zero.sum() == 0
