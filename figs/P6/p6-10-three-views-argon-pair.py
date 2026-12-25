"""P6, Chapter 10, fig:vir-three-views. The bottle, a pair of atoms, and the curve with a hole and a hill."""

from _p6_10 import (BACK, FACTOR, FULL, GREY, SMALL, STORE, arrow, ball, bottle, cos, gauge, graph, hole_and_hill, page, pi, sin,
                    tint, words)

from chb.figlib import figure


@figure("p6-10-three-views-argon-pair", size=(FULL, 2.5), kind="three-views",
        alt="Three panels. Left: a bottle with a gauge. Middle: a round window into the gas, where two argon atoms are close "
            "together and four others are far away, with arrows for their flight. Right: a curve that goes down into a grey "
            "hole and then up over a coloured hill, against the distance of two atoms.")
def fig(c):
    page(c, FULL, 2.5)
    words(c, 2.0, 5.95, "What you see")
    words(c, 6.6, 5.95, "What two atoms do")
    words(c, 11.3, 5.95, "What we compute")
    m, top = bottle(c, 0.9, 0.9, 2.2, 3.0, fill=STORE)
    gauge(c, m, top + 0.45, 0.42, 0.25, "")
    words(c, 2.0, 2.1, "argon")
    words(c, 2.0, 0.45, "a volume and a pressure", size=SMALL)
    c.circle((6.6, 3.15), 2.15, color=GREY, width=1.0, fill=tint(STORE, 0.95), layer=BACK)
    for x, y, a, near in ((6.15, 3.05, 40, 1), (6.95, 3.35, 215, 1), (5.4, 4.25, 200, 0), (7.7, 1.95, 300, 0), (5.35, 1.85, 100, 0), (7.95, 4.3, 60, 0)):
        ball(c, x, y, 0.33)
        if not near:
            u, v = cos(a * pi / 180), sin(a * pi / 180)
            arrow(c, (x + 0.38 * u, y + 0.38 * v), (x + 0.85 * u, y + 0.85 * v), color=GREY)
    words(c, 6.6, 0.45, "near for a moment", size=SMALL)
    f = graph(c, (9.7, 1.3, 13.0, 5.0), (0, 0.8), (-0.1, 0.09), (), (), "", "")
    hole_and_hill(c, f, 300, 0.8, step=0.13)
    words(c, *f(0.2, -0.085), "hole", color=GREY)
    words(c, *f(0.62, 0.075), "hill", color=FACTOR)
    words(c, 11.3, 0.45, "distance of the two atoms", size=SMALL)
