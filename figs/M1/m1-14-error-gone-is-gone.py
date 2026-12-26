"""M1, Chapter 14: a bag that turns into nothing, struck out, and a bag that turns into pieces of tangled chains."""

import math

from _m1_14 import ONE, RIGHT, WRONG, arrow, cross, hook, lines, page, panel, tangle, tint, words

from chb.figlib import FULL, figure

H = 2.5


@figure("m1-14-error-gone-is-gone", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rows. Above, with a red cross: a bag, an arrow, and an empty dashed outline. Below, with a green hook: a bag, an arrow, "
             "many small pieces, and under a lens one piece that is still a tangle of chains.")
def gone(c):
    page(c, FULL, H)
    def bag(x, y, **kw):
        c.polygon([(x - 0.7, y - 0.9), (x + 0.7, y - 0.9), (x + 0.75, y + 0.5), (x + 0.6, y + 1.0), (x + 0.35, y + 1.0), (x + 0.28, y + 0.55), (x - 0.28, y + 0.55), (x - 0.35, y + 1.0), (x - 0.6, y + 1.0), (x - 0.75, y + 0.5)], **kw)


    for y, ink in ((4.75, WRONG), (1.6, RIGHT)):
        panel(c, 0.1, y - 1.3, 13.3, y + 1.3, ink, k=0.96)
        bag(2.4, y, fill=tint(ONE, 0.7), color=ONE, width=1.3)
        arrow(c, (3.6, y), (5.0, y))
    cross(c, 0.8, 4.75, 0.25)
    hook(c, 0.8, 1.6, 0.25)
    bag(6.2, 4.75, fill=None, color="muted", width=0.9, dash="dashed")
    words(c, 7.9, 4.75, "nothing left?", WRONG, "right")
    for k in range(34):
        a, b, d = (math.sin(q * (k + 1)) * 4375.85 % 1 for q in (12.9898, 78.233, 37.719))
        u, v, s = 5.5 + 2.4 * a, 0.65 + 1.9 * b, 0.05 + 0.06 * d
        c.polygon([(u - s, v - s), (u + 1.3 * s, v - 0.6 * s), (u + 0.7 * s, v + 1.2 * s), (u - 0.8 * s, v + 0.8 * s)], fill=tint(ONE, 0.5), color=ONE, width=0.6)
    c.circle((9.6, 1.6), 1.12, fill="white", color="ink", width=1.4)
    for u, v in ((8.62, 2.15), (8.62, 1.05)):
        c.segment((7.72, 1.6), (u, v), color="muted", width=0.7)
    tangle(c, (8.95, 0.95, 10.25, 2.25), 5, 30, 11)
    lines(c, 10.95, 1.6, ("each piece:", "still chains"), "ink", "right")
