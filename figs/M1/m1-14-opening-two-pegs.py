"""M1, Chapter 14: two pegs, one from the drawer and one from the line."""

import math

from _m1_14 import GREY, ONE, page, tint, words

from chb.figlib import FULL, figure

H = 2.2


@figure("m1-14-opening-two-pegs", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two clothes pegs. Left, from the drawer: whole and smooth. Right, after two summers on the line: pale, with cracks in its "
             "skin, one arm broken off, and white powder below it.")
def two_pegs(c):
    page(c, FULL, H)
    for x, words_, old in ((3.6, "two years in the drawer", False), (10.0, "two summers on the line", True)):
        ink = tint(ONE, 0.45) if old else ONE
        fill = tint(ONE, 0.86) if old else tint(ONE, 0.5)
        left = [(-0.62, 0.0), (-0.12, 0.0), (-0.08, 1.5), (-0.2, 1.75), (-0.08, 2.0), (-0.1, 2.6), (-0.42, 4.1), (-0.95, 4.1), (-0.62, 2.4)]
        c.polygon([(x + a, 0.95 + b) for a, b in left], fill=fill, color=ink, width=1.3)
        right = [(-a, b) for a, b in left]
        if old:
            low = [right[0], (0.62, 1.9), (0.42, 2.15), (0.26, 1.95), (0.08, 2.1), right[4], right[3], right[2], right[1]]
            up = [(0.1, 2.6), (0.3, 2.5), (0.42, 2.7), (0.68, 2.55), right[7], right[6]]
            c.polygon([(x + a, 0.95 + b) for a, b in low], fill=fill, color=ink, width=1.3)
            c.polygon([(x + 0.75 + 0.94 * a, 0.95 + b - 0.25) for a, b in up], fill=fill, color=ink, width=1.3)
            for a, b, d in ((-0.55, 0.5, 0.25), (-0.6, 1.2, 0.3), (-0.62, 1.8, 0.2), (0.3, 0.7, 0.28), (0.35, 1.4, 0.25), (-0.75, 3.2, 0.3)):
                c.path([(x + a, 0.95 + b), (x + a + 0.5 * d, 0.95 + b + 0.07), (x + a + d, 0.95 + b - 0.05)], color="ink", width=0.8)
            for k in range(26):
                a = math.sin(12.9 * k + 1) * 43758.5
                b = math.sin(78.2 * k + 2) * 23421.6
                c.circle((x - 0.9 + 2.2 * (a % 1), 0.55 + 0.22 * (b % 1)), 0.035, fill="white", color=GREY, width=0.6)
        else:
            c.polygon([(x + a, 0.95 + b) for a, b in right], fill=fill, color=ink, width=1.3)
        c.circle((x, 0.95 + 1.75), 0.17, fill="white", color=GREY, width=1.6)
        words(c, x, 0.2, words_)
    words(c, 8.0, 3.6, "cracks", "mutedtext", "left")
    c.segment((8.1, 3.6), (9.25, 3.35), color="muted", width=0.7)
    words(c, 11.7, 1.35, "powder", "mutedtext", "right")
    c.segment((11.6, 1.3), (11.1, 0.8), color="muted", width=0.7)
