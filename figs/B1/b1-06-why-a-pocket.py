"""B1, Chapter 6, fig:hbn-why-pocket. Two naked haems with one oxygen molecule between them, and two haems in their pockets."""

import math

from _b1 import page, tint
from _b1_06 import BRIGHT, IRON, STORE, side, words
from chb.figlib import FILL, FULL, figure

H = 2.9


def upright(c, x, y):
    """A naked haem that stands upright, with its iron at (x, y)."""
    c.segment((x, y - 1.0), (x, y + 1.0), color="#9F1239", width=2.6)
    c.circle((x, y), 0.21, fill=IRON, color="white", width=0.6)


@figure("b1-06-why-a-pocket", size=(FULL, H), kind="drawing",
        alt="Above, two naked haems stand face to face with an oxygen molecule between their irons. An arrow leads to two haems joined by one oxygen atom, with iron(III) on both sides. Below, two folded chains, each with a haem deep in a pocket and an oxygen molecule on its iron. The chains touch, and the haems stay far apart.")
def f(c):
    page(c, FULL, H)
    y = 5.75
    upright(c, 3.0, y)
    upright(c, 5.0, y)
    c.segment((3.2, y), (4.8, y), color="muted", width=1.1, dash="dashed")
    c.segment((3.8, y), (4.2, y), color="ink", width=1.8)
    for x in (3.79, 4.21):
        c.circle((x, y), 0.17, fill=BRIGHT, color="white", width=0.6)
    c.arrow((5.9, y), (7.7, y), color="#BE123C", width=1.3)
    words(c, (6.8, y + 0.1), "electrons", "above", "#BE123C")
    words(c, (6.8, y - 0.1), "go over", "below", "#BE123C")
    upright(c, 8.6, y)
    upright(c, 9.9, y)
    c.segment((8.8, y), (9.7, y), color="ink", width=1.5)
    c.circle((9.25, y), 0.17, fill=BRIGHT, color="white", width=0.6)
    words(c, (10.3, y), "both iron(III)", "right", IRON)
    words(c, (0.2, y), "naked", "right", "ink")
    c.segment((0.2, 4.35), (13.2, 4.35), color="light", width=0.8)
    words(c, (0.2, 2.3), "in a pocket", "right", "ink")
    for x, m in ((4.55, 1), (8.75, -1)):
        pts = []
        for k in range(73):
            t = 2 * math.pi * k / 72
            r = 1.85 * (1 + 0.035 * math.sin(3 * t + m) + 0.03 * math.cos(5 * t))
            pts.append((x + 1.12 * r * math.cos(t), 2.2 + r * math.sin(t)))
        c.polygon(pts, fill=tint(STORE, 0.8), color=STORE, width=1.0, layer=FILL)
        c.rounded_rect(x - 1.35, 0.98, x + 1.35, 3.45, 0.5, fill="white", color=STORE, width=0.8)
        side(c, x, 2.35, 0.9, True, names=False)
    words(c, (11.2, 2.3), "they cannot meet", "right", STORE)
