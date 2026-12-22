"""P1, Chapter 14, fig:sti-gecko-foot. From the toe of a gecko to the molecules that touch the wall. A drawing."""

import math

from _p1_14 import PULL, pull

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"   # the skin of the animal
SKIN, WALL = "#8A6A3B", "#9FB4C0"


@figure("p1-14-gecko-foot", size=(FULL, 2.4), kind="drawing",
        alt="Three round looks at the foot of a gecko, each enlarging a part of the last. First a toe with rows of hairs on "
            "a wall. Then one hair that splits into many fine tips, each tip on the wall. Then the end of a tip: its "
            "molecules touch those of the wall, with short dashed lines between them.")
def gecko_foot(c):
    r, xs = 3.7, (3.8, 13.4, 23.0)
    for x, words in zip(xs, ("a toe with rows of hairs", "one hair, many tips", "the end of one tip"), strict=True):
        c.circle((x, 4), r, width=1.0)
        c.text((x, -0.5), words)
    for a, b, y in ((xs[0], xs[1], 3.6), (xs[1], xs[2], 3.0)):
        c.circle((a + 0.6, y), 0.42, width=0.9, color="ink")
        for s in (1, -1):
            c.segment((a + 0.6, y + s * 0.42), (b - r * math.cos(0.6), 4 + s * r * math.sin(0.6)), color="muted", width=0.6)

    def wall(x, y):
        h = math.sqrt(r * r - (y - 4) ** 2)
        a0 = math.asin((y - 4) / r)
        c.path([(x + r * math.cos(t), 4 + r * math.sin(t)) for t in [math.pi - a0 + (2 * a0 + math.pi) * k / 40 for k in range(41)]],
               color=None, closed=True, fill=tint(WALL, 0.45), layer=BACK)
        c.segment((x - h, y), (x + h, y), width=0.9)
    # the toe
    x = xs[0]
    wall(x, 2.6)
    c.path([(x - 2.9, 5.6), (x - 2.0, 5.9), (x + 1.2, 5.6), (x + 2.6, 4.7), (x + 2.9, 3.9), (x + 2.5, 3.6), (x - 2.9, 3.6)], fill=tint(SKIN, 0.5),
           closed=True, width=1.0)
    for k in range(27):
        u = x - 2.75 + 0.2 * k
        c.path([(u, 3.6), (u + 0.1, 3.1), (u + 0.3, 2.6)], width=0.5)
    # one hair
    x = xs[1]
    wall(x, 1.9)
    c.path([(x - 1.0, 7.3), (x - 0.7, 5.4), (x, 4.0)], width=4.0, color=SKIN)
    for k in range(13):
        e = x - 2.4 + 0.4 * k
        c.path([(x, 4.0), (x + 0.45 * (e - x), 3.1), (e, 2.2)], width=0.9, color=SKIN)
        c.segment((e - 0.13, 1.97), (e + 0.13, 1.97), width=1.6, color=SKIN)
        c.segment((e, 2.2), (e, 1.97), width=0.9, color=SKIN)
    # one tip
    x = xs[2]
    d = 0.86
    for row in range(5):
        for k in range(-5, 6):
            for up in (True, False):
                px = x + d * (k + 0.5 * (row % 2)) + (0.0 if up else 0.2)
                py = 4.62 + 0.75 * row if up else 3.38 - 0.75 * row
                if math.dist((px, py), (x, 4)) < r - 0.45 and (not up or abs(px - x) < 2.6):
                    c.circle((px, py), 0.41, fill=tint(SKIN if up else WALL, 0.45), width=0.6)
                    if row == 0 and up and abs(px - x) < 2.6:
                        pull(c, (px + 0.05, py - 0.45), (px + 0.15, 3.38 + 0.45), width=1.2)
    c.view(0, 26.8, -1.0, 7.8)
