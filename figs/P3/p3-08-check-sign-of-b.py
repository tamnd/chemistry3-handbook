"""P3, Chapter 8, fig:fug-check-sign. Two gases of the same density: in A some molecules stand in pairs, in B none do."""

import math

from _p3_08 import page, rect, words

from chb.figlib import FULL, figure

W = 0.9 * FULL
A = ((1.2, 4.9, 30), (2.9, 3.6, 120), (4.4, 4.75, 75), (1.7, 2.1, 160), (4.3, 2.0, 45))
SINGLE = ((2.7, 5.2), (4.9, 3.3))
B = ((7.4, 5.1), (8.9, 4.6), (10.4, 5.2), (11.4, 4.1), (7.7, 3.6), (9.6, 3.4), (7.3, 2.1), (8.75, 2.35), (10.75, 2.75), (9.8, 1.85), (11.3, 1.75), (7.0, 4.35))


@figure("p3-08-check-sign-of-b", size=(W, 2.6), aspect="auto", kind="particles",
        alt="Two boxes of the same size with twelve round molecules each. In box A ten of them touch in five pairs and two are alone. In box B all twelve are alone and lie far from "
            "each other.")
def check(c):
    page(c, W, 2.6)
    r = 0.23
    assert 2 * len(A) + len(SINGLE) == len(B) == 12
    assert min(math.dist(p, q) for i, p in enumerate(B) for q in B[:i]) > 0.75
    for x, name in ((0.6, "A"), (6.6, "B")):
        rect(c, x, 1.2, x + 5.1, 5.75, "white", "ink", 1.1)
        words(c, x + 2.55, 6.15, name)
    def ball(x, y):
        c.circle((x, y), r, n=40, fill="#9DB7E8", color="ink", width=0.7)
    for x, y, a in A:
        u = (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
        ball(x - u[0], y - u[1])
        ball(x + u[0], y + u[1])
    for x, y in (*SINGLE, *B):
        ball(x, y)
    words(c, W * 1.27, 0.55, "not to scale", "mutedtext")
