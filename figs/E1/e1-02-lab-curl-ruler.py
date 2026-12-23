"""E1, Chapter 2, fig:hai-lab-curl-ruler. A curl of yarn on squared paper, read from end to end."""

import math

from _e1 import page
from _e1_02 import STRUT

from chb.figlib import FULL, figure

YARN, S = "#C9A46A", 0.5                                 # one square is 0.5 cm, and the picture has the true size


@figure("e1-02-lab-curl-ruler", size=(FULL, 1.55), kind="drawing",
        alt="A curl of yarn on squared paper, where a square is 5 millimetres. Dashed lines stand at its two ends. Between them are 14 squares, so the curl is 7.0 "
            "centimetres long. The turns are not followed.")
def ruler(c):
    page(c, FULL, 1.55)
    x0, y0, nx, ny = 0.6, 0.35, 24, 6
    for k in range(nx + 1):
        c.segment((x0 + S * k, y0), (x0 + S * k, y0 + S * ny), color="#A9C3DE", width=0.6)
    for k in range(ny + 1):
        c.segment((x0, y0 + S * k), (x0 + S * nx, y0 + S * k), color="#A9C3DE", width=0.6)
    a, b, y = x0 + 3 * S, x0 + 17 * S, y0 + 2.5 * S
    turn = [2 * math.pi * k / 40 for k in range(8 * 40 + 1)]
    pts = [(a + 1.62 * t / (2 * math.pi) * 0.5 + 0.4 * (1 - math.cos(t)), y + 0.45 * math.sin(t)) for t in turn]
    end = max(p for p, _ in pts)
    pts = [(a + (p - pts[0][0]) * (b - a) / (end - pts[0][0]), q) for p, q in pts]
    c.path(pts, color="#8A6A35", width=4.2)
    c.path(pts, color=YARN, width=2.8)
    for x in (a, b):
        c.path([(x, y0 + 0.1), (x, y0 + ny * S + 0.25)], color="#BE123C", width=1.0, dash="dashed")
    c.arrow(((a + b) / 2 - 1.5, y0 + 5 * S + 0.25), (a + 0.05, y0 + 5 * S + 0.25), color="#BE123C", width=1.1)
    c.arrow(((a + b) / 2 + 1.5, y0 + 5 * S + 0.25), (b - 0.05, y0 + 5 * S + 0.25), color="#BE123C", width=1.1)
    c.rounded_rect((a + b) / 2 - 1.45, y0 + 5 * S + 0.02, (a + b) / 2 + 1.45, y0 + 5 * S + 0.48, 0.05, color=None, fill="white")
    c.text(((a + b) / 2, y0 + 5 * S + 0.25), STRUT + "14 squares: 7.0 cm", color="#BE123C")
