"""T3, Chapter 4, fig:svt-check-job. Four moments of one day, and the job of the liquid is asked."""

from _t3 import ENERGY, GONE, GREY, MASS, WATER, arrow, page, tint, words
from _t3_04 import dot, glass, liquid

from chb.figlib import figure


@figure("t3-04-check-which-job", size=(5.3, 3.4), kind="drawing",
     alt="Four pictures. A: two powders fall into a glass of liquid. B: a closed vessel with a hot wall on the left, vapour rises to a cold lid and drops run back. C: two layers in a glass, points of product go to the upper one, and little squares of salt stay below. D: liquid is poured over crystals on a filter, and brown liquid runs down a pipe.")
def which(c):
    page(c, 5.3, 3.4)
    for k, (x, y) in enumerate(((0.25, 4.45), (6.85, 4.45), (0.25, 0.25), (6.85, 0.25))):
        c.rounded_rect(x, y, x + 6.35, y + 4.0, 0.12, color=GREY, width=0.8, fill=tint(GREY, 0.97))
        words(c, x + 0.4, y + 3.55, "ABCD"[k], size="large")
    x, y = 3.4, 4.75
    glass(c, x, y, 2.6, 2.3, 0.75)
    for s, ink in ((-1, GONE), (1, MASS)):
        for k in range(12):
            u, v = (0.3 + k * 0.754878) % 1, (k * 0.569840) % 1
            dot(c, (x + s * (0.45 + 0.35 * u), y + 2.0 + 1.35 * v), "dot" if s < 0 else "square", ink, 0.06)
        words(c, x + s * 1.75, y + 3.1, "powder " + ("1" if s < 0 else "2"), colour="mutedtext", size="small")
    x = 9.8
    c.rounded_rect(x - 1.5, y, x + 1.5, y + 2.9, 0.25, color="ink", width=1.3, fill="white")
    liquid(c, x - 1.45, y + 0.12, x + 1.45, y + 1.1)
    arrow(c, [(x - 2.5, y + 0.6), (x - 1.0, y + 0.6)], "energy")
    words(c, x - 2.35, y + 1.05, "hot", colour=ENERGY, size="small")
    c.segment((x - 1.3, y + 2.98), (x + 1.3, y + 2.98), color=WATER, width=3.5)
    words(c, x + 2.35, y + 2.95, "cold", colour=WATER, size="small")
    for s in (-0.7, -0.2):
        c.arrow((x + s, y + 1.25), (x + s, y + 2.6), color=GREY, width=0.9, dash="dashed")
    for k in range(4):
        c.circle((x + 0.75, y + 2.55 - 0.38 * k), 0.08, fill=WATER, color=None)
    words(c, x - 2.35, y + 2.3, "vapour", colour="mutedtext", size="small")
    x, y = 3.4, 0.55
    liquid(c, x - 1.3, y, x + 1.3, y + 1.2)
    liquid(c, x - 1.3, y + 1.2, x + 1.3, y + 2.3, GREY, 0.85)
    glass(c, x, y, 2.6, 2.9, 0)
    for k in range(10):
        dot(c, (x - 1.05 + 0.22 * k, y + 1.45 + 0.6 * ((k * 0.618) % 1)), "dot", GONE, 0.07)
    for k in range(9):
        dot(c, (x - 1.05 + 0.25 * k, y + 0.2 + 0.75 * ((k * 0.754) % 1)), "square", MASS, 0.06)
    c.arrow((x + 1.75, y + 0.6), (x + 1.75, y + 1.8), color="ink", width=1.0)
    x = 9.8
    c.path([(x - 1.3, y + 2.3), (x - 0.18, y + 1.15), (x - 0.18, y + 0.1)], color="ink", width=1.3)
    c.path([(x + 1.3, y + 2.3), (x + 0.18, y + 1.15), (x + 0.18, y + 0.1)], color="ink", width=1.3)
    c.polygon([(x - 1.0, y + 1.98), (x + 1.0, y + 1.98), (x + 0.2, y + 1.17), (x - 0.2, y + 1.17)], fill="white", color=GREY, width=0.6)
    for k in range(15):
        u = k % 5
        r = k // 5
        c.polygon([(x - 0.62 + 0.28 * u + dx, y + 1.62 + 0.13 * r + dy) for dx, dy in ((0, 0), (0.12, 0.05), (0.09, 0.15), (-0.03, 0.12))] if r else [(x - 0.45 + 0.2 * u + dx, y + 1.45 + dy) for dx, dy in ((0, 0), (0.1, 0.04), (0.06, 0.13), (-0.03, 0.1))], fill="white", color=MASS, width=0.7)
    c.path([(x + 1.7, y + 3.3), (x + 0.6, y + 3.1), (x + 0.35, y + 2.2)], color=WATER, width=2.4, arrow="->")
    c.segment((x, y + 1.1), (x, y + 0.12), color=GONE, width=3.0)
    words(c, x - 1.0, y + 0.45, "dirt", colour=GONE, size="small")
    words(c, x - 2.0, y + 1.75, "crystals", colour="mutedtext", size="small")
