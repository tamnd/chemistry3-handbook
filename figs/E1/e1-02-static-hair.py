"""E1, Chapter 2, fig:hai-static. Dry hairs with equal charges stand apart, and hairs with a film lie down."""

import math

from _e1 import MINUS, PLUS, page, sign
from _e1_02 import FILL, HAIR, SKIN, STRUT, ellipse

from chb.figlib import FULL, figure


@figure("e1-02-static-hair", size=(FULL, 2.2), kind="drawing",
        alt="Two heads. On the left the hairs stand out in all directions, and each has a plus at its end. On the right the hairs lie on the head, and three small "
            "arrows show how the charge runs off along them.")
def static(c):
    page(c, FULL, 2.2)
    for k, words in enumerate(("dry: equal charges push", "with a film: the charge runs off")):
        x, y = 3.35 + 6.8 * k, 2.2
        c.path([(x - 0.42, 0.75), (x - 0.42, y - 0.6), (x + 0.42, y - 0.6), (x + 0.42, 0.75)], color="ink", width=0.9, fill=SKIN, layer=FILL)
        for s in (1, -1):
            c.path(ellipse((x + 1.07 * s, y), 0.18, 0.28), closed=True, color="ink", width=0.8, fill=SKIN, layer=FILL)
        c.path(ellipse((x, y), 1.05, 1.25), closed=True, color="ink", width=1.0, fill=SKIN)
        for s in (1, -1):
            c.circle((x + 0.38 * s, y + 0.05), 0.07, color=None, fill="ink")
        c.path(ellipse((x, y - 0.35), 0.35, 0.22, a0=200, a1=340), color="ink", width=1.0)
        c.path(ellipse((x, y), 1.05, 1.25, a0=22, a1=158), closed=True, color=HAIR, width=1.0, fill=HAIR)
        if k == 0:
            for a in range(18, 163, 12):
                u = math.radians(a)
                p, d = (x + 1.03 * math.cos(u), y + 1.23 * math.sin(u)), 1.35
                pts = [(p[0] + d * t * math.cos(u), p[1] + d * t * math.sin(u)) for t in (0, 0.5, 1)]
                c.path(pts, color=HAIR, width=1.3)
                c.circle(pts[-1], 0.13, color="white", width=0.4, fill=PLUS)
                sign(c, pts[-1], 0.075, 1)
        else:
            for s in (1, -1):
                for j in range(5):
                    w = 1.12 + 0.07 * j
                    c.path([(x + s * w * math.sin(math.pi * t * 0.62), y - 0.1 + (1.36 + 0.03 * j) * math.cos(math.pi * t * 0.62)) for t in [i / 24 for i in range(25)]], color=HAIR, width=1.3)
                pts = [(x + s * 1.62 * math.sin(math.pi * t), y - 0.1 + 1.72 * math.cos(math.pi * t)) for t in (0.2, 0.3, 0.4, 0.5)]
                c.path(pts, color=PLUS, width=1.3, arrow="->") if False else c.arrow(pts[1], pts[3], color=PLUS, width=1.4)
                c.circle(pts[0], 0.13, color="white", width=0.4, fill=PLUS)
                sign(c, pts[0], 0.075, 1)
        c.text((x, 0.38), STRUT + words)
    assert MINUS
