"""F7, Chapter 8, fig:wig-two-swings. Two swings that hang on one rope between two trees, in their two patterns."""

import math

from _f7 import page, tint
from _f7_08 import DARK, SHAKE, square

from chb.figlib import FULL, figure

LONG = 2.1


@figure("f7-08-two-swings-one-rope", size=(FULL, 2.4), kind="drawing",
        alt="Two trees with a rope between them, twice. Two swings hang on each rope. On the left both swings are out to the right, and an arrow shows that the rope has gone to the right as well. On the right one swing is out to the left and the other one to the right, and a dot marks the middle of the rope, which is at rest.")
def swings(c):
    page(c, FULL, 2.4)
    for left, tilts, words in ((0.5, (22, 22), "together"), (7.2, (-22, 22), "against each other")):
        for x in (left + 0.25, left + 5.55):
            square(c, (x - 0.13, 0.95), (x + 0.13, 4.7), color=None, fill="#92745A")
            c.circle((x, 5.05), 0.62, color=None, fill=tint("#15803D", 0.45))
        c.segment((left, 0.95), (left + 5.8, 0.95), color="muted", width=1.0)
        go = 0.22 if tilts[0] == tilts[1] else 0
        hang = [(left + 1.95 + go, 4.35), (left + 3.85 + go, 4.35)]
        c.path([(left + 0.25, 4.6), hang[0], hang[1], (left + 5.55, 4.6)], color=DARK, width=1.6)
        for (x, y), deg in zip(hang, tilts, strict=True):
            a = math.radians(deg)
            end = (x + LONG * math.sin(a), y - LONG * math.cos(a))
            c.segment((x, y), (x, y - LONG), color="muted", width=0.8, dash="dashed")
            c.segment((x, y), end, color=DARK, width=1.1)
            u = (math.cos(a), math.sin(a))
            c.segment((end[0] - 0.3 * u[0], end[1] - 0.3 * u[1]), (end[0] + 0.3 * u[0], end[1] + 0.3 * u[1]), color="#B45309", width=4.0)
            s = 1 if deg > 0 else -1
            c.arrow((end[0] + s * 0.4 * u[0], end[1] + s * 0.4 * u[1]), (end[0] + s * 0.95 * u[0], end[1] + s * 0.95 * u[1]), color=SHAKE, width=1.8)
        mid = (left + 2.9 + go, 4.35)
        if go:
            c.arrow((mid[0] - 0.35, 4.65), (mid[0] + 0.35, 4.65), color=SHAKE, width=1.8)
        else:
            c.circle(mid, 0.1, color=None, fill="#BE123C")
            c.text((mid[0], 4.7), "at rest", size="small")
        c.text((left + 2.9, 0.45), words, tick=True)
