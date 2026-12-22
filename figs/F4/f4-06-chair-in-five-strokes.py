"""F4, Chapter 6, fig:dep-strokes. How to draw a chair in five steps."""

import numpy as np
from _f4_06 import chair, page

from chb.figlib import FULL, figure

STEPS = (((5, 0), (3, 2)), ((3, 4), (4, 5)), ((0, 1), (1, 2)))


@figure("f4-06-chair-in-five-strokes", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Five drawings. Two parallel slanted lines, shifted. A point at the left that closes them. A point at the right. "
            "Then six upright lines, up at the high corners and down at the low ones. Then six lines outward, each parallel "
            "to the ring bonds next but one.")
def chair_in_five_strokes(c):
    page(c, FULL, 2.6, low=0.0)
    corners, size = chair(), 1.15
    words = ("two parallel lines", "a point at the left", "a point at the right", "six upright lines", "six lines outward")
    spots = ((2.3, 5.35), (6.75, 5.35), (11.2, 5.35), (4.1, 2.2), (9.4, 2.2))
    for step, (o, text) in enumerate(zip(spots, words), 1):
        o = np.array(o)
        for k, pairs in enumerate(STEPS, 1):
            if k <= step:
                for i, j in pairs:
                    c.segment(o + size * corners[i][0], o + size * corners[j][0], color="accent" if k == step else "ink",
                              width=1.6 if k == step else 1.2)
        for which, k in ((1, 4), (2, 5)):
            if step >= k:
                for q in corners:
                    a, b = o + size * q[0], o + size * (q[0] + 0.75 * (q[which] - q[0]))
                    c.segment(a, b, color="accent" if k == step else "ink", width=1.6 if k == step else 1.0)
        c.text(o - (0, 1.05 if step < 4 else 1.65), f"{step}. {text}")
