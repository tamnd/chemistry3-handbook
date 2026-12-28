"""E3, Chapter 7, fig:oil-summary. The wheel, the stick and the pack in one picture."""

import math

from _e3_07 import (
    FAT, FULL, GREY, GUARD, OXY, RAD, atom, bent, bottle, cross, figure, graph, knee, math, oil, oxygen, page, panel, spin, tint, words,
)


@figure("e3-07-summary-oil", size=(FULL, 2.85), aspect="auto", kind="map",
        alt="Three panels. Left, the wheel: R and ROO turn into each other, oxygen and RH go in, ROOH comes out. In the middle, the "
            "stick: a curve that is quiet for a time and then steep, with AH in the quiet part. Right, the pack: a bottle with "
            "crossed signs of light, air and warmth.")
def summary(c):
    page(c, FULL, 2.85)
    for k, (name, color, under) in enumerate((("the wheel", FAT, "it turns by itself"), ("the stick", GUARD, "it buys time"), ("the pack", GREY, "fewer starts, less oxygen"))):
        x0 = 0.15 + 4.45 * k
        panel(c, x0, 0.2, x0 + 4.25, 6.3, color)
        words(c, x0 + 2.12, 6.65, rf"\textbf{{{name}}}")
        words(c, x0 + 2.12, 0.6, under, color="mutedtext")
    x, y, r = 2.27, 3.55, 1.15
    for a, b in ((150, 32), (-30, -148)):
        c.path([(x + r * math.cos(math.radians(a + (b - a) * k / 40)), y + r * math.sin(math.radians(a + (b - a) * k / 40))) for k in range(41)], color=FAT, width=2.4, arrow="->")
    atom(c, x - r, y, "R")
    spin(c, x - r + 0.22, y)
    atom(c, x + r - 0.15, y, "ROO")
    spin(c, x + r + 0.32, y)
    atom(c, 0.75, 5.75, "O_2", OXY)
    bent(c, (1.05, 5.7), (x - 0.2, y + r + 0.12), 0.15, OXY)
    atom(c, 3.8, 1.3, "RH")
    bent(c, (3.75, 1.6), (x + 0.35, y - r - 0.1), -0.12)
    atom(c, 0.85, 1.3, "ROOH")
    bent(c, (x - 0.35, y - r - 0.1), (0.85, 1.6), -0.12)
    f = graph(c, (0, 10), (0, 10), (5.2, 1.6, 8.5, 5.3), [], [], "", "", grid=False)
    pts = [(t / 10, knee(t / 10, 6, 0.05, 2.4, 0.15)) for t in range(98)]
    f.trace([t for t, _ in pts], [v for _, v in pts], RAD, 2.0)
    p, q = f.P((0, 0.9)), f.P((6, 2.6))
    c.polygon([p, (q[0], p[1]), (p[0], q[1])], fill=tint(GUARD, 0.55), color=GUARD, width=0.9)
    atom(c, *f.P((1.5, 3.6)), "AH", GUARD)
    words(c, 6.85, 1.25, "time")
    words(c, 5.35, 5.65, "hydroperoxide", pos="right")
    bottle(c, 11.9, 1.4, 3.6, 1.3, 1.0, color="#78350F", glass=tint("#78350F", 0.55), oil="#D9A441")
    for h, name in ((4.6, "light"), (3.3, "air"), (2.0, "warmth")):
        words(c, 9.95, h + 0.3, name)
        c.arrow((9.4, h), (10.7, h), color=GREY)
        cross(c, 10.95, h, 0.15)
