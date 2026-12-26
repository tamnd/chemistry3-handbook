"""P6, Chapter 8, fig:qui-sit-still. Atoms at 0 K as points, crossed out, and as clouds of places."""

from _p6_08 import FULL, GREY, WAY, cross, page, tint, words

from chb.figlib import figure


@figure("p6-08-error-cold-atoms-sit-still", size=(FULL, 2.7), kind="drawing",
        alt="Left: twenty small sharp dots on a grid, crossed out. Right: the same grid with twenty soft round clouds, darkest in the middle.")
def f(c):
    page(c, FULL, 2.7)
    a, y0 = 1.05, 1.65
    for x0, name, cloud in ((1.1, "sit still on a point", False), (8.1, "a cloud of places, always the same", True)):
        for i in range(5):
            for j in range(4):
                p = (x0 + a * i, y0 + a * j)
                if cloud:
                    for r, k in ((0.42, 0.90), (0.34, 0.78), (0.26, 0.62), (0.18, 0.45), (0.10, 0.25)):
                        c.circle(p, r, color=tint(WAY, k), fill=tint(WAY, k), width=0.1)
                else:
                    c.circle(p, 0.05, color="ink", fill="ink", width=0.3)
        words(c, x0 + 2 * a, 0.75, name, color=WAY if cloud else "ink")
        words(c, x0 + 2 * a, 6.1, "0 K", color=GREY)
    cross(c, 0.8, 1.35, 5.6, 5.1)
    c.segment((6.75, 0.6), (6.75, 6.2), color=GREY, width=0.6)
