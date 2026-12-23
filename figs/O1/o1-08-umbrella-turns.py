"""O1, Chapter 8, fig:sub-umbrella. Three moments of the exchange, the still picture of interactive/umbrella-turns."""

import numpy as np
from _o1_08 import CENTRE, IN, OUT, ball, dash, page, umbrella, words

from chb.figlib import FULL, figure

PARTS = (0.02, 0.25, 0.5, 0.75, 0.98)


@figure("o1-08-umbrella-turns", size=(FULL, 1.75), kind="drawing",
        alt="Five moments from left to right. A blue ball O comes from the left to a dark carbon ball with three white hydrogen balls and a brown "
            "ball Br on the right. The three hydrogen balls lean to the left in the first moment, they stand upright in the middle one, "
            "and they lean to the right in the last one, where Br is far away.")
def umbrella_turns(c):
    page(c, FULL, 1.75)
    s = 0.36
    for x, n in zip((1.75, 4.25, 6.73, 9.25, 11.75), PARTS, strict=True):
        o, k, b, *hs = [np.array(p) for p in umbrella(n)]
        x -= s * (o[0] + b[0]) / 2
        see = lambda p, x=x: np.array([x + s * (p[0] + 0.3 * p[2]), 2.75 + 1.25 * s * (p[1] - 0.16 * p[2])])
        for p, part in ((o, n), (b, 1 - n)):
            if part > 0.95:
                c.segment(see(p), see(k), color="ink", width=1.4)
            elif part > 0.05:
                dash(c, see(p), see(k), "ink", 1.2)
        hs.sort(key=lambda p: p[2])
        c.segment(see(k), see(hs[0]), color="ink", width=1.3)
        ball(c, see(hs[0]), 0.12, "white")
        c.segment(see(k), see(hs[1]), color="ink", width=1.3)
        ball(c, see(hs[1]), 0.12, "white")
        ball(c, see(k), 0.17, CENTRE)
        c.segment(see(k), see(hs[2]), color="ink", width=1.3)
        ball(c, see(hs[2]), 0.12, "white")
        ball(c, see(o), 0.2, IN, "$\\mathrm{O}$")
        ball(c, see(b), 0.25, OUT)
        words(c, x + s * b[0], 2.05, r"$\mathrm{Br}$", OUT)
    c.path([(0.6, 1.15), (12.9, 1.15)], color="muted", width=0.8, arrow="->")
    for x, t in ((1.75, "lean to the left"), (6.73, "upright, in one plane"), (11.75, "lean to the right")):
        words(c, x, 0.65, t)
    words(c, 6.73, 4.05, "the three bonds that nobody touches", "mutedtext")
