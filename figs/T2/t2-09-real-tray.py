"""T2, Chapter 9, fig:dst-real-tray. One tray cut open, with channel, plate, froth and small wall."""

import random

from _t2_09 import BACK, FULL, GREY, LIQUID, MARK, VAPOUR, WATER, page, tint, words

from chb.figlib import figure


@figure("t2-09-real-tray", size=(FULL, 3.3), kind="apparatus",
        alt="A plate with holes between two walls. Liquid comes down a channel on the left, runs to the right across the plate and falls over a "
            "small wall into a channel on the right. Vapour rises through the holes, makes bubbles and a layer of froth, and a few drops "
            "fly up above it.")
def views(c):
    page(c, FULL, 3.3)
    a, b, y = 1.2, 10.0, 2.7
    for x in (a, b):
        c.segment((x, 0.9), (x, 7.8), color="ink", width=2.0)
    left, right = a + 1.2, b - 1.3
    n = 26
    d = (right - a) / n
    for i in range(n):
        if a + d * i > left + 0.25:
            c.segment((a + d * i, y), (a + d * (i + 0.66), y), color="ink", width=3.0, layer=MARK)
    c.segment((a, y), (left + 0.25, y), color="ink", width=3.0, layer=MARK)
    c.segment((left, 7.8), (left, y + 0.45), color="ink", width=1.6)                              # the channel from above
    c.segment((right, y + 0.95), (right, 0.9), color="ink", width=1.6)                            # the small wall, and the next channel
    liquid = tint(LIQUID, 0.55)
    c.polygon([(a, y + 0.04), (right, y + 0.04), (right, y + 0.95), (left, y + 0.95), (left, 5.0), (a, 5.0)], fill=liquid, color=None, width=0, layer=BACK)
    c.path([(right, y + 0.95), (right + 0.45, y + 0.9), (right + 0.75, y + 0.5), (right + 0.85, 1.9), (b, 1.9), (b, 0.9), (right, 0.9), (right, 1.9),
            (right + 0.55, 1.9), (right + 0.45, y + 0.5), (right, y + 0.6)], closed=True, fill=liquid, color=None, layer=BACK)
    c.polygon([(left, y + 0.95), (right, y + 0.95), (right, y + 1.9), (left, y + 1.9)], fill=tint(LIQUID, 0.82), color=None, width=0, layer=BACK)
    rng = random.Random(9)
    placed = []
    while len(placed) < 120:
        froth = len(placed) > 34
        p = (rng.uniform(left + 0.2, right - 0.15), rng.uniform(y + 0.98, y + 1.85) if froth else rng.uniform(y + 0.2, y + 0.9))
        r = rng.uniform(0.08, 0.15) if froth else rng.uniform(0.05, 0.09)
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > (0.85 * (r + s)) ** 2 for q, s in placed):
            placed.append((p, r))
    for p, r in placed:
        c.circle(p, r, fill="#FFFFFF", color=WATER, width=0.7)
    for p in ((3.4, 5.1), (4.3, 5.6), (5.5, 5.15), (6.4, 5.8), (7.4, 5.2), (8.1, 5.5)):
        c.circle(p, 0.06, fill=LIQUID, color=LIQUID, width=0.3)
    for x in (3.4, 4.9, 6.4, 7.9):
        c.arrow((x, 1.2), (x, 2.45), color=VAPOUR, width=1.8)
        c.arrow((x + 0.35, 6.1), (x + 0.35, 7.3), color=VAPOUR, width=1.8)
    c.arrow((a + 0.6, 7.4), (a + 0.6, 5.4), color=LIQUID, width=1.8)
    c.arrow((a + 0.6, 4.4), (a + 0.6, 3.2), color=LIQUID, width=1.8)
    for v, p, t in ((5.6, (8.16, 5.5), "a drop"), (4.4, (8.5, 4.4), "froth"), (3.65, (right + 0.02, y + 0.92), "small wall"),
                    (2.7, (8.6, 2.7), "plate with holes")):
        c.segment((10.35, v), p, color=GREY, width=0.7)
        words(c, 10.45, v, t, pos="right")
    words(c, 10.45, 1.3, "next channel", pos="right")
    c.segment((10.35, 1.3), (9.4, 1.3), color=GREY, width=0.7)
    words(c, 5.6, 0.6, "vapour from below", colour=VAPOUR)
    words(c, a + 0.6, 8.05, "liquid", colour=LIQUID)
