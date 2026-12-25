"""B2, Chapter 13, idle circle."""

import math

from _b2 import adp, atp
from _b2_13 import CLOSED, DOWN, PHOSPHATE, UP, half, lines, page, sugar, words

from chb.figlib import FULL, figure

H = 2.5


@figure("b2-13-idle-circle", size=(FULL, H), kind="drawing",
        alt="A circle of two arrows between glucose at the top and two pyruvate at the bottom. On the left two ATP and two GTP go in, on the right two ADP, two GDP and four phosphates come out, and wavy lines show heat.")
def f(c):
    page(c, FULL, H)
    x, y, r = 6.7, 3.15, 1.75
    for a, b, ink in ((112, 248, DOWN), (-68, 68, UP)):
        way = [(x + 1.2 * r * math.cos(math.radians(a + (b - a) * k / 40)), y + r * math.sin(math.radians(a + (b - a) * k / 40))) for k in range(41)]
        c.path(way[:-2], color=ink, width=2.6)
        c.arrow(way[-3], way[-1], color=ink, width=2.6)
    sugar(c, x, y + r, 0.34)
    words(c, x, y + r + 0.65, "glucose")
    half(c, x - 0.38, y - r, 0.32)
    half(c, x + 0.38, y - r, 0.32)
    words(c, x, y - r - 0.65, "2 pyruvate")
    words(c, x - 0.5, y, "down", DOWN)
    words(c, x + 0.6, y, "up", UP)
    for k in range(4):
        atp(c, 0.65 + 0.8 * k, y + 0.1, 0.33, "")
        adp(c, 10.3 + 0.8 * k, y + 0.1, 0.33, "")
        c.circle((10.3 + 0.8 * k, y - 0.4), 0.1, fill=PHOSPHATE, color=PHOSPHATE, width=0.8)
    words(c, 1.85, y - 0.75, "2 ATP and 2 GTP go in")
    lines(c, 11.5, y - 1.15, ["2 ADP, 2 GDP", "and 4 phosphates"])
    c.arrow((3.55, y + 0.1), (4.3, y + 0.1), width=1.6)
    c.arrow((9.1, y + 0.1), (9.85, y + 0.1), width=1.6)
    for k in range(3):
        u = 10.6 + 0.9 * k
        c.path([(u + 0.09 * math.sin(j / 2.2), y + 0.95 + 0.045 * j) for j in range(21)], color=CLOSED, width=1.4)
    words(c, 11.5, y + 2.25, "heat", CLOSED)
