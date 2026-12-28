"""T3, Chapter 5, fig:cbr-families. Three families of catalysts and how each leaves the product."""

import math

from _t3 import GREY, MASS, ROUND, page, tint, words
from _t3_05 import glass

from chb.figlib import figure


@figure("t3-05-solid-dissolved-alive", size=(5.3, 3.2), kind="drawing",
     alt="Three glasses. In the first grains of a solid lie on a filter and small dots of product pass below. In the second small violet stars of a dissolved complex swim evenly among the dots of the product. In the third two large folded shapes with a pocket swim in water with the dots.")
def families(c):
    page(c, 5.3, 3.2)
    for x, t, u in ((2.35, "solid", "stays on the filter"), (6.73, "dissolved", "must be fished out"), (11.1, "enzyme", "large, and in water")):
        words(c, x, 7.5, t)
        words(c, x, 0.65, u, colour="mutedtext")
        glass(c, x, 1.3, 3.3, 5.4, 0.86, pale=0.86)
    pts = [((0.3 + i * 0.754878) % 1, (0.1 + i * 0.569840) % 1) for i in range(26)]
    x = 2.35
    c.segment((x - 1.62, 3.1), (x + 1.62, 3.1), color="ink", width=1.2, dash="dashed")
    for j in range(3):
        for i in range(6 - j % 2):
            c.circle((x - (5 - j % 2) * 0.27 + 0.54 * i, 3.4 + 0.46 * j), 0.26, fill=tint(GREY, 0.4), color=GREY, width=0.7)
    for u, v in pts[:14]:
        c.circle((x - 1.45 + 2.9 * u, 1.5 + 1.4 * v), 0.085, fill=MASS, color=None)
    x = 6.73
    stars = ((-1.0, 2.2), (0.45, 2.0), (-0.3, 3.3), (1.05, 3.45), (-1.05, 4.6), (0.4, 4.85))
    for u, v in pts:
        q = (x - 1.45 + 2.9 * u, 1.55 + 4.1 * v)
        if min(math.hypot(q[0] - x - a, q[1] - b) for a, b in stars) > 0.4:
            c.circle(q, 0.085, fill=MASS, color=None)
    for u, v in stars:
        for k in range(3):
            a = math.radians(60 * k + 15)
            c.segment((x + u - 0.27 * math.cos(a), v - 0.27 * math.sin(a)), (x + u + 0.27 * math.cos(a), v + 0.27 * math.sin(a)), color=ROUND, width=1.2)
        c.circle((x + u, v), 0.12, fill=ROUND, color="white", width=0.5)
    x = 11.1
    for u, v in pts[:18]:
        q = (x - 1.45 + 2.9 * u, 1.55 + 4.1 * v)
        if min(math.hypot(q[0] - x + 0.5, q[1] - 4.5), math.hypot(q[0] - x - 0.45, q[1] - 2.55)) > 0.95:
            c.circle(q, 0.085, fill=MASS, color=None)
    for cx, cy, turn in ((x - 0.5, 4.5, 20), (x + 0.45, 2.55, 200)):
        out = []
        for i in range(73):
            a = 2 * math.pi * i / 72
            r = 0.72 + 0.06 * math.sin(5 * a) - 0.42 * math.exp(-(((i - 36) / 5) ** 2))
            out.append((cx + r * math.cos(a + math.radians(turn)), cy + r * math.sin(a + math.radians(turn))))
        c.polygon(out[:-1], fill=tint(ROUND, 0.75), color=ROUND, width=1.1)
