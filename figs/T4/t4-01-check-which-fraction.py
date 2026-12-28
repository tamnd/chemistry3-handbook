"""T4, Chapter 1, Section 1. Three vessels behind a still, for the check."""

import math

from _t4_01 import FILL, FULL, GREY, TAR, arrow, figure, flame, page, vessel, words

COLOURS = "real"
H = 1.95


@figure("t4-01-check-which-fraction", size=(FULL, H), kind="drawing",
        alt="A round still over a fire with a black rest on its bottom. A pipe leads to three glasses with the numbers 1, 2 and 3. The liquid in glass 1 is nearly clear, in glass 2 yellow and in glass 3 brown. An arrow above them says: the still gets hotter.")
def way(c):
    page(c, FULL, H)
    x, y, r = 2.1, 2.55, 1.15
    a0 = 205
    c.path([(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(a0, 336, 5)], closed=True, color=None, width=0, fill=TAR, layer=FILL)
    c.path([(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(75, -256, -5)], width=1.3)
    p, q = (x + r * math.cos(math.radians(75)), y + r * math.sin(math.radians(75))), (x - r * math.cos(math.radians(75)), y + r * math.sin(math.radians(75)))
    c.path([q, (q[0], 4.35), (4.0, 4.35), (4.75, 3.55)], width=1.3)
    c.path([p, (p[0], 3.95), (3.8, 3.95), (4.3, 3.35)], width=1.3)
    flame(c, x - 0.35, 0.55, 0.45)
    flame(c, x + 0.35, 0.55, 0.45)
    words(c, 3.55, 1.45, ["this", "stayed"], pos="right", colour=GREY)
    c.path([(3.5, 1.5), (2.85, 1.8)], color=GREY, width=0.9, arrow="->")
    for k, colour in enumerate(("#FBF4D9", "#EFC94C", "#8A5A24")):
        u = 6.5 + 2.6 * k
        vessel(c, u, 1.25, 1.2, 1.7, colour, 0.62)
        words(c, u, 0.7, f"{k + 1}")
    arrow(c, [(5.9, 3.55), (12.4, 3.55)], colour=GREY, width=1.2)
    words(c, 9.1, 3.95, "the still gets hotter")
