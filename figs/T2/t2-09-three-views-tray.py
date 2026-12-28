"""T2, Chapter 9, fig:dst-three-views-tray. A floor of the tower, one bubble with its molecules, and one corner on the diagram."""

import random

from _t2_09 import FULL, GREY, LIQUID, MARK, MOLECULES, OUR, STILL, VAPOUR, WATER, dot, page, rect, square, tint, tray, words

from chb.figlib import figure

LIGHT, HEAVY = MOLECULES, STILL


@figure("t2-09-three-views-tray", size=(FULL, 2.95), kind="three-views",
        alt="Three panels. A floor with holes between two walls, with liquid on it and vapour that bubbles through. A bubble in the "
            "liquid with molecules of two kinds and arrows across its border. The square with the curve and one corner of the steps.")
def views(c):
    page(c, FULL, 2.95)
    for x, name in ((2.1, "a floor in the tower"), (6.5, "one bubble"), (11.0, "one corner")):
        words(c, x, 7.05, name)
    for x in (0.5, 3.7):
        c.segment((x, 1.5), (x, 6.3), color="ink", width=1.8)
    tray(c, 0.55, 3.65, 3.3, 1.3, lip=0.75, chan=0.45, k=0.62)
    c.segment((1.0, 6.3), (1.0, 3.6), color="ink", width=1.1)
    c.arrow((0.77, 6.0), (0.77, 4.3), color=LIQUID, width=1.3)
    for x in (1.45, 2.15, 2.85):
        c.arrow((x, 1.9), (x, 3.1), color=VAPOUR, width=1.3)
        c.arrow((x, 4.4), (x, 5.5), color=VAPOUR, width=1.3)
        for d, h in ((-0.12, 3.5), (0.12, 3.72), (-0.05, 3.92)):
            c.circle((x + d, h), 0.09, fill="#FFFFFF", color=WATER, width=0.8, layer=MARK)
    words(c, 2.1, 0.95, ["liquid runs across,", "vapour comes through"])
    rng = random.Random(4)
    rect(c, 4.6, 1.7, 8.4, 6.3, colour=GREY, fill=STILL, k=0.88, width=0.8)
    mid = (6.5, 4.0)
    c.circle(mid, 1.25, fill=tint(WATER, 0.88), color=WATER, width=1.4)
    out = [(4.9 + 0.62 * i + (0.3 if j % 2 else 0), 1.98 + 0.52 * j) for j in range(9) for i in range(6)]
    out = [p for p in out if p[0] < 8.25 and (p[0] - mid[0]) ** 2 + (p[1] - mid[1]) ** 2 > 1.5 ** 2]
    n = round(OUR.floors[3][0] * len(out))
    kinds = [LIGHT] * n + [HEAVY] * (len(out) - n)
    rng.shuffle(kinds)
    for p, k in zip(out, kinds, strict=True):
        c.circle(p, 0.15, fill=k, color=k, width=0.4)
    for (x, y), k in (((6.0, 4.5), LIGHT), ((6.9, 4.65), LIGHT), ((6.45, 3.9), HEAVY), ((7.1, 3.8), LIGHT), ((6.0, 3.35), LIGHT)):
        c.circle((x, y), 0.15, fill=k, color=k, width=0.4)
    c.arrow((7.35, 5.4), (6.95, 4.95), color=HEAVY, width=1.6)
    c.arrow((7.35, 3.35), (7.9, 2.95), color=HEAVY, width=1.6, dash="dashed")
    c.arrow((5.45, 5.35), (5.8, 4.85), color=LIGHT, width=1.6)
    c.circle((4.8, 0.95), 0.12, fill=LIGHT, color=LIGHT, width=0.4)
    words(c, 5.0, 0.95, "A", pos="right")
    c.circle((5.7, 0.95), 0.12, fill=HEAVY, color=HEAVY, width=0.4)
    words(c, 5.9, 0.95, "B, an invented moment", pos="right")
    g = square(c, 9.6, 2.35, 3.4, ticks=[0, 0.5, 1])
    x, y = OUR.floors[3]
    a, b = OUR.floors[2][0], OUR.passes(4)
    c.path([g(a, y), g(x, y), g(x, b)], color="ink", width=1.5)
    dot(c, g(x, y))
