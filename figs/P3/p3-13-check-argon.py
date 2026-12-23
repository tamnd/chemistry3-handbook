"""P3, Chapter 13, fig:sqz-check-argon. Pairs and single atoms before and after argon came in."""

import math

from _p3_13 import ARGON, SKY, page, rect, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
PAIRS = ((0.55, 0.6, 20), (1.9, 1.85, 80))
ONES = ((1.3, 0.35), (0.4, 1.7), (2.25, 0.8), (1.25, 1.3))
GAS = ((0.95, 0.95), (1.7, 0.75), (0.95, 2.1), (2.3, 1.35))


@figure("p3-13-check-argon", size=(FULL, 2.7), kind="particles",
        alt="Three vessels. Before: a small box with two pairs and four single atoms. With fixed walls: the same box, the "
            "same particles and four argon atoms more. Under a piston: a box that is larger, with the same particles and four "
            "argon atoms.")
def check_argon(c):
    page(c, FULL, 2.7)
    def cell(x, w, h, argon, lid, title):
        s, u = h / 2.4, w / 2.6
        rect(c, x, 0.7, x + w, 0.7 + h, "white", "#4B5563", 1.3)
        if lid:
            rect(c, x + 0.03, 0.7 + h, x + w - 0.03, 0.95 + h, "#B4BBC4", "#4B5563", 0.8)
        for a, b, t in PAIRS:
            t = math.radians(t)
            for q in (-1, 1):
                c.circle((x + a * u + q * 0.13 * math.cos(t), 0.7 + b * s + q * 0.13 * math.sin(t)), 0.16, fill=SKY, color="ink", width=0.6)
        for a, b in ONES:
            c.circle((x + a * u, 0.7 + b * s), 0.16, fill=SKY, color="ink", width=0.6)
        if argon:
            for a, b in GAS:
                c.circle((x + a * u, 0.7 + b * s), 0.19, fill=tint(ARGON, 0.4), color=ARGON, width=0.9)
        words(c, (x + w / 2, 6.45), title, color="mutedtext")


    cell(0.4, 2.8, 2.6, False, False, "before")
    cell(4.9, 2.8, 2.6, True, False, "fixed walls")
    cell(9.4, 3.6, 4.0, True, True, "piston")
    c.circle((5.2, 4.75), 0.19, fill=tint(ARGON, 0.4), color=ARGON, width=0.9)
    words(c, (5.5, 4.75), "argon", pos="right", color=ARGON, gap=1)
    c.circle((0.75, 4.75), 0.16, fill=SKY, color="ink", width=0.6)
    words(c, (1.05, 4.75), "A", pos="right", color=SKY, gap=1)
