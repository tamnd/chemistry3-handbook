"""O3, Chapter 1: same pass both ways."""

from _o3_01 import IN, OUT, math, page, words

from chb.figlib import FULL, figure

def way_over(top, n=90):
    out = []
    for i in range(n + 1):
        s = i / n
        base = 1.5 - 0.6 * s
        out.append((1.0 + 8.0 * s, base + (top - 1.2) * math.sin(math.pi * s) ** 2))
    return out


@figure("o3-01-same-pass-both-ways", size=(FULL, 2.3), aspect="auto", kind="energy-profile",
        alt="Two valleys, R on the left and P on the right, and two passes between them. The solid pass is 20 kJ/mol lower than the "
            "dashed one. On the solid pass an arrow to the right and an arrow to the left have the number 3200, and on the dashed "
            "pass both have the number 1.")
def same_pass_both_ways(c):
    page(c, FULL, 2.3)
    c.path(way_over(3.75), color="ink", width=1.6)
    c.path(way_over(5.1), color="ink", width=1.2, dash="dashed")
    words(c, 0.95, 1.1, "R")
    words(c, 9.05, 0.5, "P")
    c.arrow((5.0, 3.9), (5.0, 4.95), color="mutedtext", width=0.8, both=True)
    words(c, 5.0, 2.7, "20 kJ/mol lower", "mutedtext")
    for y, t, dash in ((4.55, "1", "dashed"), (2.2, "3200", "solid")):
        c.segment((9.3, y + 0.75), (10.2, y + 0.75), color="ink", width=1.5, dash=dash)
        words(c, 10.4, y + 0.75, "this pass", pos="right")
        c.arrow((9.3, y + 0.15), (10.2, y + 0.15), color=IN, width=1.1)
        words(c, 10.4, y + 0.15, t + " there", IN, pos="right")
        c.arrow((10.2, y - 0.45), (9.3, y - 0.45), color=OUT, width=1.1)
        words(c, 10.4, y - 0.45, t + " back", OUT, pos="right")
