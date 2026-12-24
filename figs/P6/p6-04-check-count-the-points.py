"""P6, Chapter 4, fig:mon-check-points. Squared paper with a quarter circle of the radius 5, to count on."""

from _p6_04 import FULL, GREY, MANY, SMALL, arrow, cos, page, pi, sin, words

from chb.figlib import figure


@figure("p6-04-check-count-the-points", size=(FULL, 2.7), kind="drawing",
        alt="Squared paper with numbers on both axes and a quarter of a circle with the radius 5 around the "
            "corner. No points are marked.")
def f(c):
    page(c, FULL, 2.7)
    x0, y0, a = 3.9, 0.8, 0.9
    for i in range(7):
        if i:
            c.segment((x0 + a * i, y0), (x0 + a * i, y0 + 5.9 * a), color=GREY, width=0.5)
            if i < 6:
                c.segment((x0, y0 + a * i), (x0 + 6.2 * a, y0 + a * i), color=GREY, width=0.5)
            words(c, x0 + a * i, y0 - 0.28, str(i), size=SMALL)
            if i < 6:
                words(c, x0 - 0.2, y0 + a * i, str(i), pos="left", size=SMALL)
    c.path([(x0 + 5 * a * cos(pi * t / 180), y0 + 5 * a * sin(pi * t / 180)) for t in range(91)], color=MANY, width=1.8)
    arrow(c, (x0, y0), (x0 + 6.6 * a, y0), width=1.2)
    arrow(c, (x0, y0), (x0, y0 + 6.1 * a), width=1.2)
    words(c, x0 + 6.6 * a + 0.35, y0, "$j_x$")
    words(c, x0 - 0.45, y0 + 6.1 * a - 0.1, "$j_y$")
