"""T6, Chapter 1, section 1. Three things that are nearly like the three vessels."""

import math

from _t6 import GREY, TANK, TUBE, page, panel, soft, tint, words
from _t6_01 import FULL, figure

COLOURS = "real"
H = 2.75
TEA, WATER, BLOOD = "#A65E1A", "#3B82B5", "#A61B1B"


@figure("t6-01-like-what", size=(FULL, H), kind="drawing",
        alt="Three drawings. A teapot with tea inside: everything stays in it for the same time. A lake with a stream that comes in and a stream that leaves. A fine blood vessel, in which red cells follow each other in a row.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 6.85, "A pot of tea", GREY)
    x, y = 2.15, 3.6
    c.path([(x + 1.25 * math.cos(math.pi * i / 30), y + 1.0 * math.sin(math.pi * i / 30)) for i in range(61)], closed=True, color=GREY, width=1.8, fill=tint(TEA, 0.55))
    c.path([(x + 1.15, y - 0.2), (x + 1.75, y + 0.25), (x + 1.9, y + 0.85)], color=GREY, width=4.5)
    c.path([(x - 1.12 - 0.62 * math.sin(math.pi * i / 16), y + 0.45 - 0.9 * i / 16) for i in range(17)], color=GREY, width=3.2)
    c.rounded_rect(x - 0.55, y + 0.9, x + 0.55, y + 1.1, 0.08, color=GREY, fill=tint(GREY, 0.4))
    c.circle((x, y + 1.25), 0.13, color=GREY, fill=tint(GREY, 0.4))
    for i in range(7):
        c.segment((x - 0.75 + 0.22 * i, y - 0.55 - 0.1 * (i % 2)), (x - 0.6 + 0.22 * i, y - 0.5 - 0.1 * (i % 3)), color="#5B3A1A", width=1.6)
    words(c, 2.25, 1.0, ["nothing in, nothing out,", "until somebody pours"])
    panel(c, 4.55, 0.1, 8.9, 6.85, "A lake", TANK)
    shore = [(5.6, 3.6), (5.75, 4.3), (6.4, 4.65), (7.2, 4.55), (7.8, 4.15), (7.95, 3.5), (7.5, 2.95), (6.7, 2.8), (6.0, 2.95)]
    c.path(soft([(4.65, 5.2), (5.1, 4.95), (5.2, 4.5), (5.9, 4.3)]), color=tint(WATER, 0.35), width=5)
    c.path(soft([(7.7, 3.1), (8.1, 2.8), (8.3, 2.4), (8.8, 2.2)]), color=tint(WATER, 0.35), width=5)
    c.path(soft(shore, True), closed=True, color="#4B7A3A", width=2.0, fill=tint(WATER, 0.4))
    c.arrow((4.75, 5.6), (5.4, 5.3), width=1.2)
    c.arrow((8.0, 2.35), (8.6, 1.95), width=1.2)
    for a, b in ((6.3, 3.9), (7.0, 3.5), (6.7, 4.2)):
        c.path([(a, b), (a + 0.12, b + 0.08), (a + 0.25, b), (a + 0.38, b + 0.08), (a + 0.5, b)], color="#ffffff", width=1.4)
    words(c, 6.7, 1.0, ["a stream in, a stream out,", "and the wind stirs"])
    panel(c, 9.05, 0.1, 13.35, 6.85, "A fine blood vessel", TUBE)
    c.path([(9.1, 4.3), (13.3, 4.3), (13.3, 3.1), (9.1, 3.1)], closed=True, color=None, width=0, fill=tint("#E9B44C", 0.7))
    for v in (3.1, 4.3):
        c.segment((9.1, v), (13.3, v), color="#8C4A4A", width=3.0)
    for i in range(5):
        xx = 9.65 + 0.78 * i
        c.path([(xx + 0.2 * math.cos(math.pi * j / 12), 3.7 + 0.42 * math.sin(math.pi * j / 12)) for j in range(25)], closed=True, color=BLOOD, width=1.0, fill=tint(BLOOD, 0.25))
    c.arrow((10.3, 4.85), (12.1, 4.85), width=1.2)
    words(c, 11.2, 1.0, ["one cell after the other,", "nobody overtakes"])
