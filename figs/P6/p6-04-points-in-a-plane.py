"""P6, Chapter 4, fig:mon-plane. The states of a floor as points in a quarter of a circle with the radius 10."""

from _p6_04 import (FILL, FULL, GREY, MANY, MARK, SMALL, WAY, arrow, card, cos, count_plane, page, pi, points_in_plane, rect, sin,
                    words)

from chb.figlib import figure


@figure("p6-04-points-in-a-plane", size=(FULL, 3.0), kind="drawing",
        alt="Squared paper with a quarter of a circle of the radius 10. The 69 crossings inside are blue dots, and each "
            "one colours the square to its lower left. White steps stay between the squares and the curve. Beside it: "
            "69 points, area 78.5.")
def f(c):
    page(c, FULL, 3.0)
    x0, y0, a = 1.3, 0.85, 0.56
    inside = points_in_plane(10)
    assert len(inside) == count_plane(10) == 69 and round(pi * 25, 1) == 78.5
    for i in range(12):
        c.segment((x0 + a * i, y0), (x0 + a * i, y0 + 11 * a), color=GREY, width=0.35)
        c.segment((x0, y0 + a * i), (x0 + 11 * a, y0 + a * i), color=GREY, width=0.35)
    for i, j in inside:
        rect(c, x0 + a * (i - 1), y0 + a * (j - 1), x0 + a * i, y0 + a * j, color=GREY, fill=WAY, k=0.82, width=0.35, layer=FILL)
        c.circle((x0 + a * i, y0 + a * j), 0.07, color=WAY, width=0.3, fill=WAY, layer=MARK)
    c.path([(x0 + 10 * a * cos(pi * t / 180), y0 + 10 * a * sin(pi * t / 180)) for t in range(91)], color=MANY, width=1.8)
    arrow(c, (x0, y0), (x0 + 11 * a + 0.35, y0), width=1.1)
    arrow(c, (x0, y0), (x0, y0 + 11 * a + 0.35), width=1.1)
    for i in (1, 5, 10):
        words(c, x0 + a * i, y0 - 0.27, str(i), size=SMALL)
        words(c, x0 - 0.2, y0 + a * i, str(i), pos="left", size=SMALL)
    words(c, x0 + 11 * a + 0.4, y0 - 0.32, "$j_x$")
    words(c, x0 - 0.5, y0 + 11 * a + 0.25, "$j_y$")
    card(c, 9.0, 4.7, 13.0, 5.9, ["69 points,", "each owns a square"], color=WAY)
    card(c, 9.0, 2.9, 13.0, 4.1, ["the quarter circle", "has the area 78.5"], color=MANY)
    words(c, 11.0, 2.1, "The white steps at the edge", size=SMALL, color=GREY)
    words(c, 11.0, 1.7, "are what the count misses.", size=SMALL, color=GREY)
