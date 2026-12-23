"""P3, Chapter 2, fig:acc-check-hot. Four events with an ideal gas, for the check. The answers are not in the figure."""

import math

from _p3 import GREY, STRUT, WORK, page, tint
from _p3_02 import COOL, STEEL, cylinder, molecules

from chb.figlib import FULL, figure

W, H = FULL, 2.35


@figure("p3-02-check-hot-or-cold", size=(W, H), kind="drawing",
        alt="Four pictures. A: a piston is pushed down fast on a gas. B: a gas streams into an empty bulb through an open tap. C: a gas pushes a piston up fast. D: a paddle stirs a gas in a wrapped vessel with a fixed lid.")
def check(c):
    page(c, W, H)
    heads = ("a fast push", "into an empty bulb", "out, and fast", "a paddle, wrapped")
    for k, words in enumerate(heads):
        x = 1.7 + 3.37 * k
        c.text((x, 5.5), r"\textbf{" + "ABCD"[k] + "}")
        c.text((x, 0.5), STRUT + words)
    for x, level, down in ((1.7, 1.1, True), (8.44, 2.0, False)):
        top = cylinder(c, x - 0.75, 1.1, 1.5, 3.0, level, rod=0.9)
        molecules(c, (x - 0.75, 1.1, x + 0.75, 1.05 + level), 8, seed=5, colour=COOL)
        old = 1.1 + (2.3 if down else 0.9)
        c.segment((x - 0.72, old), (x + 0.72, old), color=GREY, width=0.8, dash="dashed")
        c.arrow((x + 1.0, 3.9 if down else 2.2), (x + 1.0, 2.6 if down else 3.5), color=WORK, width=2.0)
        c.segment((x - 0.3, top + 0.9), (x + 0.3, top + 0.9), color=STEEL, width=3.0)
    for x, n in ((4.3, 9), (5.84, 0)):
        c.circle((x, 2.7), 0.62, color="ink", width=1.5, fill=tint(COOL, 0.75) if n else "white")
        if n:
            molecules(c, (x - 0.47, 2.25, x + 0.42, 3.15), 8, seed=8, colour=COOL)
    c.polygon([(4.88, 2.58), (5.26, 2.58), (5.26, 2.82), (4.88, 2.82)], fill=tint(COOL, 0.75), color=None)
    for y in (2.58, 2.82):
        c.segment((4.9, y), (5.24, y), color="ink", width=1.5)
    c.arrow((4.95, 2.7), (5.95, 2.7), color=WORK, width=1.3)
    c.text((5.8, 3.65), STRUT + "empty", color="mutedtext")
    x = 11.81
    c.polygon([(x - 1.1, 0.95), (x + 1.1, 0.95), (x + 1.1, 3.85), (x - 1.1, 3.85)], fill=tint("#A16207", 0.7), color="#A16207", width=0.8)
    c.polygon([(x - 0.8, 1.25), (x + 0.8, 1.25), (x + 0.8, 3.55), (x - 0.8, 3.55)], fill=tint(COOL, 0.75), color="ink", width=1.6)
    molecules(c, (x - 0.8, 1.25, x + 0.8, 3.5), 9, seed=12, colour=COOL)
    c.segment((x, 1.9), (x, 4.4), color=STEEL, width=2.6)
    c.polygon([(x - 0.5, 1.75), (x + 0.5, 1.75), (x + 0.5, 2.3), (x - 0.5, 2.3)], fill=tint(STEEL, 0.4), color=STEEL, width=0.8)
    ring = [(x + 0.45 * math.cos(a), 4.6 + 0.16 * math.sin(a)) for a in [math.radians(200 + 14 * j) for j in range(21)]]
    c.path(ring, color=WORK, width=1.6)
    c.arrow(ring[-2], (ring[-1][0] - 0.12, ring[-1][1] + 0.0), color=WORK, width=1.6)
