"""M3, Chapter 9, fig:lum-core. A fibre along its axis: a flat ray stays in the core, a steep one is lost in the coat."""

import math

from _m3_09 import BACK, RED, page, ray, rect, words

from chb.figlib import FULL, figure

H = 2.15
COLOURS = "real"
assert round(math.degrees(math.asin(1.444 / 1.450)), 1) == 84.8


@figure("m3-09-core-and-coat", size=(FULL, H), kind="drawing",
        alt="A long glass fibre cut along its axis: a bright core in the middle and a coat above and below. One ray goes in at a small slope and turns back at the border of core and coat again and again. A second "
            "ray, much steeper, crosses the border and gets lost in the coat.")
def core(c):
    page(c, FULL, H)
    x0, x1 = 2.4, 13.0
    a, b, d, e = 0.75, 1.85, 3.25, 4.35
    rect(c, x0, a, x1, e, colour="#5B8FA3", width=1.0, fill="#DDEBF0", layer=BACK)
    rect(c, x0, b, x1, d, colour="#5B8FA3", width=1.0, fill="#A9D3E3", layer=BACK)
    pts = [(x0 - 1.3, 1.62), (x0, 2.2)]
    x, y, up, slope = x0, 2.2, 1, 0.42
    while True:
        goal = d - 0.02 if up > 0 else b + 0.02
        nx = x + (goal - y) / (up * slope)
        if nx > x1 - 0.25:
            pts.append((x1 - 0.25, y + up * slope * (x1 - 0.25 - x)))
            break
        pts.append((nx, goal))
        x, y, up = nx, goal, -up
    ray(c, pts, colour="#D97706", width=2.0)
    ray(c, [(x0 - 0.9, 4.05), (x0, 2.95), (x0 + 0.55, b), (x0 + 1.03, a + 0.12)], colour=RED, width=1.8)
    words(c, x0 + 1.4, 1.3, "lost in the coat", pos="right", gap=0, colour=RED)
    words(c, x1 - 0.15, 1.3, "coat, index 1.444", pos="left", gap=0)
    words(c, x1 - 0.15, 3.8, "coat, index 1.444", pos="left", gap=0)
    words(c, x0 + 0.3, 3.8, "core, index 1.450", pos="right", gap=0)
    c.segment((x0 + 2.9, 3.62), (x0 + 3.3, 2.95), color="muted", width=0.7)
    words(c, x0 - 1.55, 4.55, "too steep", pos="right", gap=0, colour=RED)
    words(c, x0 - 2.2, 1.1, "flat enough", pos="right", gap=0, colour="#B45309")
    words(c, (x0 + x1) / 2, 0.35, "not to scale, and all angles drawn far too large", colour="mutedtext")
