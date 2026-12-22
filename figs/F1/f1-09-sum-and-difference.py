"""F1, Chapter 9, fig:eig-sum-difference. The two motions of the pendulums that keep their form, with their times."""

import math

import numpy as np

from _f1_09 import KEEP, OTHER, W0SQ, W_DIFF, W_SUM

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert (round(2 * math.pi / W_SUM, 3), round(2 * math.pi / W_DIFF, 3)) == (1.419, 1.389) and W0SQ == 19.6


@figure("f1-09-sum-and-difference", size=(FULL, 2.6), panels=2, kind="drawing",
        alt="Left: two pendulums out to the right by the same amount, with a relaxed spring between them; one swing takes 1.419 seconds. "
            "Right: one pendulum out to the left and one to the right, with a stretched spring between them; one swing takes 1.389 seconds.")
def sum_and_difference(*cs):
    long, a = 2.0, 0.32
    for c, signs, colour, words, period in zip(cs, ((1, 1), (-1, 1)), (KEEP, OTHER), ("side by side: (1, 1)", "against each other: (1, −1)"),
                                               ("1.419 s", "1.389 s"), strict=True):
        c.fixed = 1.0
        c.path([(0.2, 2.5), (4.2, 2.5)], color="muted", width=1.2)
        tips = []
        for x, s in zip((1.3, 3.1), signs, strict=True):
            c.path([(x, 2.5), (x, 0.3)], color="light", width=0.8, dash="dashed")
            q = np.array([x + s * long * math.sin(a), 2.5 - long * math.cos(a)])
            c.path([(x, 2.5), q], color="ink", width=0.9)
            tips.append(q)
        ph.spring(c, tips[0], tips[1], coils=8, width=0.22, lead=0.3)
        for q, s in zip(tips, signs, strict=True):
            c.circle(q, 0.19, color=colour, fill=colour)
            c.arrow((q[0], q[1] - 0.42), (q[0] - s * 0.62, q[1] - 0.42), color=colour, width=1.6)
        c.text((2.2, -0.28), f"one swing: {period}", pos="center", gap=0)
        c.view(-0.1, 4.5, -0.5, 2.7)
        c.caption = words
