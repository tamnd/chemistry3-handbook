"""P3, Chapter 8, fig:fug-check-crowd. Two mixtures of twelve molecules: two dark ones in box 1, eight in box 2."""

import math

from _p3_08 import page, rect, words

from chb.figlib import FULL, figure

W = 0.9 * FULL
DARK, PALE = "#1E3A8A", "#F6D9A8"
SPOTS = ((0.8, 3.8), (2.2, 3.95), (3.5, 3.65), (4.55, 3.9), (0.55, 2.55), (1.75, 2.75), (2.9, 2.55), (4.25, 2.6), (1.0, 1.3), (2.15, 1.5), (3.45, 1.35), (4.6, 1.2))


@figure("p3-08-check-in-a-crowd", size=(W, 2.6), aspect="auto", kind="particles",
        alt="Two boxes of the same size with twelve molecules each. The left box has two dark molecules and ten light ones. The right box has eight dark molecules and four light ones.")
def crowd(c):
    page(c, W, 2.6)
    for x, name, dark in ((0.6, "left", {4, 7}), (6.6, "right", {0, 2, 3, 5, 6, 8, 9, 11})):
        assert len(dark) in (2, 8) and len(SPOTS) == 12
        rect(c, x, 1.2, x + 5.1, 5.75, "white", "ink", 1.1)
        words(c, x + 2.55, 6.15, name)
        for k, (u, v) in enumerate(SPOTS):
            c.circle((x + u, 0.9 + v), 0.24, n=40, fill=DARK if k in dark else PALE, color="ink", width=0.7)
    words(c, W * 1.27, 0.55, "not to scale", "mutedtext")
