"""B1, Chapter 12, fig:dna-paper. The flat ladder of paper with its measures, and the same ladder after two turns, in one scale."""

import math

import numpy as np
from _b1 import DNA, page, tint
from _b1_12 import GREY, SECOND, paint, say
from chb.figlib import FULL, figure

H, S = 3.55, 0.27                                           # cm on the page for each cm of paper
LONG, RUNGS, RADIUS, TURNS = 28.8, 8, 2.0, 2


@figure("b1-12-lab-paper-screw", size=(FULL, H), kind="drawing",
        alt="Left, a flat ladder of paper, 28.8 centimetres long and 4 centimetres wide, with two rails, eight rungs and seven windows. Right, in the same scale, the ladder after two turns: it is 14 centimetres long, and its front rail goes from the lower left to the upper right.")
def f(c):
    page(c, FULL, H)
    x, y = 3.3, 0.65
    at = lambda u, v: (x + S * u, y + S * v)
    c.polygon([at(0, 0), at(4, 0), at(4, LONG), at(0, LONG)], color=None, fill=tint(GREY, 0.75))
    high = (LONG - 0.5 * RUNGS) / (RUNGS - 1)
    for k in range(RUNGS - 1):
        v = 0.5 + k * (high + 0.5)
        c.polygon([at(0.5, v), at(3.5, v), at(3.5, v + high), at(0.5, v + high)], color="ink", width=0.6, fill="white")
    for u, ink in ((0, DNA), (3.5, SECOND)):
        c.polygon([at(u, 0), at(u + 0.5, 0), at(u + 0.5, LONG), at(u, LONG)], color="ink", width=0.5, fill=ink)
    c.path([at(-1.2, 0), at(-1.2, LONG)], color="ink", width=0.8, arrow="<->")
    say(c, x - 0.5, y + S * LONG / 2, "28.8 cm", pos="left")
    say(c, x + 2 * S, 0.3, "4 cm")
    say(c, x + 4 * S + 0.25, y + S * (LONG - 0.25), "rung, 5 mm", GREY, "right")
    say(c, x + 4 * S + 0.25, y + S * (LONG - 2.3), "window", GREY, "right")
    tall = math.sqrt(LONG ** 2 - (2 * math.pi * RADIUS * TURNS) ** 2)
    assert round(tall, 1) == 14.1
    ox, oy = 9.7, 4.55 - S * tall / 2
    spot = lambda s, v, r=1.0: (ox + S * RADIUS * r * s * math.cos(2 * math.pi * TURNS * v), oy + S * tall * v, -s * r * math.sin(2 * math.pi * TURNS * v))
    pieces = []
    for s, ink in ((1, DNA), (-1, SECOND)):
        way = [spot(s, v) for v in np.linspace(0, 1, 121)]
        pieces += [(q[1][2], ink, 4.2, [p[:2] for p in q]) for q in zip(way[::2], way[1::2], way[2::2])]
    for k in range(RUNGS):
        v = k / (RUNGS - 1)
        for a, b in zip(np.linspace(-1, 1, 9), np.linspace(-1, 1, 9)[1:]):
            p, q = spot(1, v, a), spot(1, v, b)
            pieces.append(((p[2] + q[2]) / 2, tint(GREY, 0.45), 3.2, [p[:2], q[:2]]))
    paint(c, pieces)
    c.path([(ox + 1.0, oy), (ox + 1.0, oy + S * tall)], color="ink", width=0.8, arrow="<->")
    say(c, ox + 1.2, 4.55, "14 cm", pos="right")
    say(c, ox, oy - 0.55, "after two turns", GREY)
    c.path([(6.2, 4.55), (7.9, 4.55)], color=GREY, width=1.2, arrow="->")
    say(c, 7.0, 4.95, "two turns", GREY)
