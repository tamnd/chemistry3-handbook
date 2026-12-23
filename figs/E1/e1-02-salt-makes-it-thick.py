"""E1, Chapter 2, fig:hai-salt. Balls of surfactant without salt, and long threads with salt."""

import math

from _e1 import METAL, MINUS, page, polar, sign, tail, water
from _e1_02 import STRUT
from _e1_tails import ball

from chb.figlib import FULL, figure


def thread(c, pts, gap=0.3, length=0.34, r=0.1):
    """A long thread of surfactant along a line, cut open: tails to the middle, heads on both sides."""
    out, need = [], 0.0
    for a, b in zip(pts, pts[1:], strict=False):
        d = math.dist(a, b)
        while need < d:
            t = need / d
            out.append(((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))))
            need += gap
        need -= d
    c.path(pts, color="#D3E9F5", width=22)
    for p, a in out:
        for s in (1, -1):
            q = polar(p, a + 90 * s, length + 0.1)
            tail(c, q, a - 90 * s, length, 4, 0.03, width=0.8)
            c.circle(q, r, fill=MINUS, color="white", width=0.4)
            sign(c, q, 0.55 * r, -1)


def wave(x0, x1, y, high, turn, start):
    return [(x0 + (x1 - x0) * t, y + high * math.sin(2 * math.pi * turn * t + start)) for t in [j / 80 for j in range(81)]]


@figure("e1-02-salt-makes-it-thick", size=(FULL, 2.25), kind="particles",
        alt="Two pictures of water with surfactant. Without salt there are five round balls with their heads outside. With salt there are three long threads "
            "that cross each other, with small plus ions near the heads.")
def salt(c):
    page(c, FULL, 2.25)
    w = 6.3
    for k, words in enumerate(("without salt: balls that roll", "with salt: threads that catch")):
        x = 0.15 + 6.9 * k
        water(c, x, 0.75, x + w, 5.55, skin=False)
        if k == 0:
            for i, p in enumerate(((1.15, 4.4), (3.2, 4.55), (5.2, 4.2), (2.05, 2.0), (4.35, 1.95))):
                ball(c, (x + p[0], p[1]), 10, length=0.55, r=0.13, core=0.1, bend=14, start=90 + 17 * i)
        else:
            for y, high, turn, start in ((4.35, 0.42, 0.9, 0.4), (1.95, 0.42, 0.8, 2.8)):
                thread(c, wave(x + 0.45, x + w - 0.45, y, high, turn, start))
            thread(c, [(x + 0.8 + 4.7 * t, 5.0 - 3.75 * t + 0.35 * math.sin(2 * math.pi * t)) for t in [j / 60 for j in range(61)]])
            for p in ((0.35, 3.1), (1.6, 3.15), (4.9, 3.1), (3.9, 5.3), (5.85, 2.75), (2.9, 1.0), (4.0, 3.45), (1.1, 1.05), (5.95, 5.3)):
                q = (x + p[0], p[1])
                c.circle(q, 0.13, color="white", width=0.5, fill=METAL)
                sign(c, q, 0.07, 1)
        c.text((x + w / 2, 0.38), STRUT + words)
