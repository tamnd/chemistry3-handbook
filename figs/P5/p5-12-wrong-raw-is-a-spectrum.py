"""P5, Chapter 12, fig:ftr-wrong-raw. What a piece of the raw signal is, wrong and right."""

import math

from _p5 import RIGHT, WRONG
from _p5_10 import (
    FULL,
    GREY,
    INK,
    Graph,
    W,
    cross,
    figure,
    frame,
    hook,
    page,
    say,
    says,
)

H = 3.2
RAINBOW = ("#B91C1C", "#B45309", "#0F766E", "#1D4ED8", "#6D28D9")


def raw(x):
    return sum(math.cos(2 * math.pi * f * x) for f in (0.8, 1.0, 1.2, 1.45, 1.7, 1.95)) / 6


@figure("p5-12-wrong-raw-is-a-spectrum", size=(FULL, H), kind="drawing",
        alt="Left, crossed out: the raw signal is cut into five pieces, and each piece leads to one colour. Right, with a hook: one small piece in the middle leads to all five colours of the spectrum.")
def draw(c):
    page(c, FULL, H)
    w = (W - 0.75) / 2
    for x, right in ((0.25, False), (0.5 + w, True)):
        frame(c, x, 0.75, x + w, H * 2.54 - 0.15, color=RIGHT if right else WRONG, width=1.1)
        (hook if right else cross)(c, x + 0.45, 7.35)
        say(c, x + 0.85, 7.35, "each piece holds all colours" if right else "each piece is one colour", pos="right")
        g = Graph(c, (x + 0.4, 4.6, x + w - 0.4, 6.8), (-2.5, 2.5), (-0.7, 1.05))
        g.line([(k / 40, raw(k / 40)) for k in range(-100, 101)], INK, 1.4)
        for k, ink in enumerate(RAINBOW):
            a = x + 0.4 + (w - 0.8) * (k + 0.5) / 5
            y = 2.0
            c.rounded_rect(a - 0.42, y - 0.35, a + 0.42, y + 0.35, 0.08, color=ink, fill=ink, width=0.8)
            c.arrow((g.x(0.9) if right else a, 4.45), (a, 2.45), color=GREY, width=1.1)
            if not right and k:
                c.segment((a - (w - 0.8) / 10, 4.6), (a - (w - 0.8) / 10, 6.8), color=GREY, width=0.8, dash="dashed")
        if right:
            c.polygon([(g.x(0.6), 4.6), (g.x(1.2), 4.6), (g.x(1.2), 6.6), (g.x(0.6), 6.6)], color=GREY, fill=None, width=1.2)
        say(c, x + w / 2, 1.2, "the colours of the light", color=GREY)
    says(c, W - 0.3, 0.35, "drawn, the signal is invented")
