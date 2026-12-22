"""F1, Chapter 9, fig:eig-prob-arrows. Five arrows and their images under one matrix that is not named."""

import numpy as np

from _f1_09 import FIRST
from _f1_09e import HIDDEN

from chb.figlib import FULL, figure

IN = ((1, 0), (0.8, 0.8), (0, 1), (-0.4, 1), (1.2, -0.6))


@figure("f1-09-prob-arrows", size=(FULL, 1.55), panels=5, kind="drawing",
        alt="Five pairs of a thin arrow and a thick arrow from one point. In the second pair both point up to the right in one line, and the "
            "thick one is twice as long. In the fifth pair both point down to the right in one line, and the thick one is a little "
            "shorter. In the other three pairs the thick arrow has another direction.")
def prob_arrows(*cs):
    for c, v in zip(cs, IN, strict=True):
        c.fixed = 0.9
        w = HIDDEN @ v
        side = np.array((-w[1], w[0])) / np.hypot(*w) * 0.07 if abs(v[0] * w[1] - v[1] * w[0]) < 1e-9 else np.zeros(2)
        c.arrow(tuple(-side), tuple(w - side), color=FIRST, width=2.4)
        c.arrow(tuple(side), tuple(np.array(v) + side), color="ink", width=1.0)
        c.circle((0, 0), 0.05, color="ink", fill="ink")
        c.view(-0.75, 1.75, -0.65, 1.95)
