"""A1, Chapter 13, fig:ubg-error-straight. Four errors that all go one way, and four that do not know of each other."""

import math

from _a1_13 import RIGHT, SOURCES, STRUT, WRONG, page
from chb.figlib import FULL, figure

H, K = 2.05, 4.1
TURN = {"iodine": 100, "end point": 20, "glass": -60, "repeats": 140}


@figure("a1-13-error-add-them-straight", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left four arrows of 0.30, 0.60, 0.10 and 0.40 stand one after the other in one line, 1.4 long. On the right the same four arrows turn in different directions, and the end is about half as far from the start.")
def straight(c):
    page(c, FULL, H)
    c.text((3.2, 4.8), STRUT + "all four go the same way", color="mutedtext")
    c.text((10.4, 4.8), STRUT + "each has its own direction", color="mutedtext")
    x, y = 0.35, 2.7
    for name, u, colour in SOURCES:
        c.arrow((x, y), (x + K * u - 0.03, y), color=colour, width=2.4)
        c.text((x + K * u / 2, y + (0.4 if name != "glass" else -0.4)), STRUT + name, color=colour)
        x += K * u
    c.brace((x, y - 0.75), (0.35, y - 0.75), color=WRONG)
    c.text(((x + 0.35) / 2, y - 1.4), STRUT + "1.4", color=WRONG)
    o = p = (9.6, 1.05)
    for name, u, colour in SOURCES:
        t = math.radians(TURN[name])
        q = (p[0] + K * u * math.cos(t), p[1] + K * u * math.sin(t))
        c.arrow(p, q, color=colour, width=2.4)
        c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), STRUT + name, pos={"iodine": "left", "end point": "below", "glass": "right", "repeats": "right"}[name], color=colour, gap=6)
        p = q
    r = math.dist(o, p) / K
    assert 0.6 < r < 0.85
    c.segment(o, p, color=RIGHT, width=1.6, dash="dashed")
    c.circle(o, 0.08, n=20, fill="ink", color="ink")
    c.text((o[0], o[1] - 0.35), STRUT + f"start, and the end is {r:.1f} away", color=RIGHT)
    c.segment((6.6, 0.4), (6.6, 4.9), color="light", width=0.9)
