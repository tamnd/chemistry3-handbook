"""T3, Chapter 4, fig:svt-four-jobs. One liquid with four hats, and the question that belongs to each."""

import math

from _t3 import ENERGY, GONE, GREY, MASS, WATER, arrow, page, tint, words
from _t3_04 import dot, glass, grains, liquid

from chb.figlib import figure


@figure("t3-04-four-jobs", size=(5.3, 3.5), kind="drawing",
     alt="Four cards. To dissolve: a glass with grains that become points, question: does it take the thing apart? To mix and to move: a glass with a stirrer, question: is it thin enough for the pump? To carry heat: wavy arrows go into the liquid and out of it, question: where does the heat go? To separate and to wash: two layers with an arrow of points from the lower to the upper one, question: does it leave easily at the end?")
def jobs(c):
    page(c, 5.3, 3.5)
    cards = ((0.25, 4.6, "to dissolve", ["Does it take", "the thing apart?"]), (6.85, 4.6, "to mix and to move", ["Is it thin enough", "for the pump?"]),
             (0.25, 0.25, "to carry heat", ["Where does", "the heat go?"]), (6.85, 0.25, "to separate and to wash", ["Does it leave", "easily at the end?"]))
    for x, y, name, ask in cards:
        c.rounded_rect(x, y, x + 6.35, y + 4.1, 0.12, color=GREY, width=0.8, fill=tint(GREY, 0.96))
        words(c, x + 0.25, y + 3.65, name, pos="right")
        words(c, x + 4.75, y + 1.7, ask, colour="mutedtext", line=0.45)
    X, w, h = 1.75, 2.3, 2.6
    x, y = 0.25 + X, 4.6 + 0.4
    glass(c, x, y, w, h, 0.75)
    grains(c, x, y + 0.02, 1.0, 0.5, 0.18)
    for k in range(26):
        u, v = (0.3 + k * 0.754878) % 1, (k * 0.569840) % 1
        c.circle((x - 1.0 + 2.0 * u, y + 0.65 + 1.15 * v), 0.045, fill=GONE, color=None)
    x = 6.85 + X
    glass(c, x, y, w, h, 0.75)
    c.segment((x, y + 0.55), (x, y + 2.95), color=GREY, width=2.0)
    c.segment((x - 0.5, y + 0.55), (x + 0.5, y + 0.55), color=GREY, width=3.2)
    for s in (-1, 1):
        c.path([(x + s * (0.62 + 0.25 * math.sin(a)), y + 0.95 - 0.5 * math.cos(a) * s) for a in [math.pi * i / 16 for i in range(17)]], color=WATER, width=1.3, arrow="->")
    x, y = 0.25 + X, 0.25 + 0.4
    glass(c, x, y, w, h, 0.75)
    arrow(c, [(x - 0.6, y + 0.95), (x + 0.45, y + 0.95)], "energy")
    arrow(c, [(x + 0.65, y + 1.35), (x + 0.65, y + 2.95)], "energy")
    dot(c, (x - 0.75, y + 0.95), "dot", ENERGY, 0.14)
    x = 6.85 + X
    glass(c, x, y, w, h, 0)
    liquid(c, x - w / 2, y, x + w / 2, y + 1.0)
    liquid(c, x - w / 2, y + 1.0, x + w / 2, y + 2.0, GREY, 0.85)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color="ink", width=1.3)
    for k in range(9):
        dot(c, (x - 0.85 + 0.21 * k, y + 1.25 + 0.35 * ((k * 0.618) % 1)), "dot", MASS, 0.06)
    for k in range(3):
        dot(c, (x - 0.6 + 0.6 * k, y + 0.35), "dot", MASS, 0.06)
    arrow(c, [(x, y + 0.45), (x, y + 1.15)], "mass")
