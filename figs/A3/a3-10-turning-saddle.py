"""A3, Chapter 10: turning saddle."""

import math

from _a3_10 import ANALYTE, INK, METAL, RIGHT, WRONG, page, words
from chb.figlib import FULL, figure


@figure("a3-10-turning-saddle", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Two saddles, each drawn as a net of lines, up at the left and right ends and down at the front and back. On the left "
            "one, which stands still, a ball rolls off over the front edge. On the right one a round arrow shows the turning, and "
            "the ball stays in the middle.")
def turning_saddle(c):
    page(c, FULL, 2.2)
    def saddle(x, y):
        def at(u, v):
            return x + 2.3 * u + 0.75 * v, y + 0.95 * (u * u - v * v) + 0.75 * v
        for k in range(-4, 5):
            s = k / 4
            r = math.sqrt(max(0, 1 - s * s))
            if r:
                ink = INK if k == 0 else METAL
                c.path([at(-r + 2 * r * j / 24, s) for j in range(25)], color=ink, width=1.1 if k == 0 else 0.7)
                c.path([at(s, -r + 2 * r * j / 24) for j in range(25)], color=ink, width=1.1 if k == 0 else 0.7)
        c.path([at(math.cos(t / 20 * math.pi), math.sin(t / 20 * math.pi)) for t in range(40)], color=INK, width=1.4, closed=True)
        return at

    def ball(p):
        c.circle((p[0], p[1] + 0.22), 0.22, fill=ANALYTE, color=ANALYTE, layer=3)

    at = saddle(3.4, 3.6)
    c.circle((3.4, 3.82), 0.22, fill="white", color=ANALYTE, width=1.2, layer=3)
    ball(at(0, -0.72))
    c.arrow(at(0.06, -0.15), at(0.1, -0.52), color=WRONG, width=1.5)
    c.arrow((2.75, 1.75), (2.45, 1.05), color=WRONG, width=1.5)
    words(c, 3.4, 0.5, "it stands still: the ball rolls off")
    at = saddle(10.0, 3.6)
    ball(at(0, 0))
    c.path([(10 + 2.1 * math.cos(t), 1.75 + 0.45 * math.sin(t)) for t in [math.pi * (1.12 + 0.72 * k / 30) for k in range(31)]], color=RIGHT, width=1.6)
    t = math.pi * 1.84
    c.arrow((10 + 2.1 * math.cos(t), 1.75 + 0.45 * math.sin(t)), (12.05, 1.66), color=RIGHT, width=1.6)
    words(c, 10.0, 0.5, "it turns: the ball stays")
