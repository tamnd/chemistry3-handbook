"""T1, Chapter 12, Section 3. A small tank, one that is twice as wide and high, and the eight small ones that fill it. The moving picture
is interactive/cos-wall."""

import math

from _t1 import MAIN, page
from _t1_12 import MASS, PLANT, tint, words

from chb.figlib import FULL, figure

H, SIZE, UNIT, GAP, TURN, TILT = 2.75, 2, 1.25, 0.3, math.radians(35), math.radians(22)
FACES = [((1, 0, 0), 0.45), ((-1, 0, 0), 0.45), ((0, 1, 0), 0.85), ((0, -1, 0), 0.6), ((0, 0, 1), 0.68), ((0, 0, -1), 0.68)]


def seen(p):
    """A point in space on the paper: right, up, and how near it is."""
    x, z = p[0] * math.cos(TURN) + p[2] * math.sin(TURN), -p[0] * math.sin(TURN) + p[2] * math.cos(TURN)
    return x, p[1] * math.cos(TILT) - z * math.sin(TILT), z * math.cos(TILT) + p[1] * math.sin(TILT)


def box(c, at, middle, side):
    """A tank as a box, with the seams of its sheets one unit apart."""
    n = round(side)
    for normal, light in FACES:
        if seen(normal)[2] <= 0:
            continue
        a = (normal[1], normal[2], normal[0])
        b = (normal[2], normal[0], normal[1])

        def spot(u, v, normal=normal, a=a, b=b):
            q = [middle[k] + side * (normal[k] / 2 + u * a[k] + v * b[k]) for k in range(3)]
            return at[0] + UNIT * seen(q)[0], at[1] + UNIT * seen(q)[1]

        c.path([spot(-0.5, -0.5), spot(0.5, -0.5), spot(0.5, 0.5), spot(-0.5, 0.5)], closed=True, color=PLANT, width=1.1, fill=tint(MASS, light), layer=MAIN)
        for k in range(1, n):
            c.segment(spot(k / n - 0.5, -0.5), spot(k / n - 0.5, 0.5), color=PLANT, width=0.5, layer=MAIN)
            c.segment(spot(-0.5, k / n - 0.5), spot(0.5, k / n - 0.5), color=PLANT, width=0.5, layer=MAIN)


@figure("t1-12-wall-and-volume", size=(FULL, H), kind="drawing",
        alt="Three drawings of tanks with square sides, seen from above and from the side. On the left is one small tank of 6 sheets. In the middle is a tank twice as wide, deep and high; the seams show four sheets on each side, 24 in all. On the right stand eight small tanks a little apart, in two layers of four, with 48 sheets in all.")
def way(c):
    page(c, FULL, H)
    y = 3.95
    box(c, (1.35, y), (0, 0, 0), 1)
    box(c, (5.2, y), (0, 0, 0), SIZE)
    step = 1 + GAP
    small = [tuple(step * (k - (SIZE - 1) / 2) for k in (i, j, m)) for i in range(SIZE) for j in range(SIZE) for m in range(SIZE)]
    for q in sorted(small, key=lambda q: seen(q)[2]):
        box(c, (10.5, y), q, 1)
    for x, name, sheets in ((1.35, "small", 6), (5.2, "twice as wide and high", 24), (10.5, "eight small ones", 48)):
        words(c, x, 1.05, name)
        words(c, x, 0.55, f"{sheets} sheets", colour="mutedtext")
