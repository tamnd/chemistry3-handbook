"""T1, Chapter 2, Section 2. The same flow in a pipe of the width 1 and in one of the width 1/2."""

import math

from _t1 import FILL, GREY, MAIN, WATER, page, tint, words

from chb.figlib import FULL, figure

H = 1.95
Y, R1, R2, L1, SQ = 2.75, 1.0, 0.5, 1.15, 0.34
L2 = L1 * (R1 / R2) ** 2
assert abs(R1 ** 2 * L1 - R2 ** 2 * L2) < 1e-12 and L2 == 4 * L1


def end(x, r, a0=0, a1=360):
    return [(x + SQ * r * math.sin(math.radians(a)), Y + r * math.cos(math.radians(a))) for a in range(a0, a1 + 1, 5)]


@figure("t1-02-narrow-and-wide", size=(FULL, H), kind="drawing",
        alt="A wide pipe that becomes a narrow one with half its width. In the wide part a coloured box of water is short, and the speed is 0.40 metres per second. In the narrow part the box is four times as long and the speed is 1.6 metres per second. Under both boxes stands the same volume, 0.125 litres.")
def way(c):
    page(c, FULL, H)
    x0, xa, xb, x1 = 0.7, 4.7, 5.5, 12.7
    outline = [*end(x0, R1, 180, 360), (xa, Y + R1), (xb, Y + R2), *end(x1, R2, 0, 180), (xb, Y - R2), (xa, Y - R1)]
    c.path(outline, closed=True, color=None, fill=tint(GREY, 0.92), layer=FILL)
    for a, r, length in ((2.4, R1, L1), (6.6, R2, L2)):
        c.path([*end(a, r, 180, 360), *end(a + length, r, 0, 180)], closed=True, color=WATER, width=0.8, fill=tint(WATER, 0.7), layer=FILL)
        c.path(end(a + length, r), closed=True, color=WATER, width=1.1, fill=tint(WATER, 0.45), layer=FILL)
        y = Y - r - 0.35
        for x in (a, a + length):
            c.segment((x, y - 0.12), (x, y + 0.12), width=0.9)
        c.segment((a, y), (a + length, y), width=0.9)
        words(c, a + length / 2, 0.95, "0.125 L")
    for s in (-1, 1):
        c.path([(x0, Y + s * R1), (xa, Y + s * R1), (xb, Y + s * R2), (x1, Y + s * R2)], width=1.4)
    c.path(end(x0, R1), closed=True, width=1.2, layer=MAIN)
    c.path(end(x1, R2), closed=True, width=1.2, layer=MAIN)
    c.arrow((1.3, Y), (2.0, Y), color=WATER, width=1.6)
    c.arrow((11.75, Y), (12.5, Y), color=WATER, width=1.6)
    words(c, 3.0, Y + R1 + 0.6, "20 mm: 0.40 m/s")
    words(c, 8.9, Y + R1 + 0.6, "10 mm: 1.6 m/s, four times as fast")
    words(c, 6.73, 0.35, "The same box each second.", colour="mutedtext")
