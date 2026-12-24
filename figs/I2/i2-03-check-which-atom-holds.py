"""I2, Chapter 3, fig:cis-check-atom. Two ions with a nitrite of three balls without letters, and their distances. The right one is invented."""

import math

from _i2_03 import BACK, metal, page, panel, polar

from chb.figlib import FULL, figure

GREY = "#64748B"


@figure("i2-03-check-which-atom-holds", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="Two ions. In both three grey balls without letters stand for the nitrite. On the left the ball next to cobalt is 193 from it, and two other "
            "balls are 123 from this ball. On the right the ball next to cobalt is 191 from it, the next one follows after 129, and the last after 120.")
def check_which_atom_holds(c):
    page(c, FULL, 2.15)

    def line(p, q, pm, side):
        c.segment(p, q, color="ink", width=1.8, layer=BACK)
        m, d = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), math.dist(p, q)
        v = (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
        c.text((m[0] + side * 0.36 * v[0], m[1] + side * 0.3 * v[1]), rf"\strut {pm}", gap=0)

    for k in range(2):
        panel(c, 0.13 + 6.66 * k, 0.1, 6.67 + 6.66 * k, 5.35, ("the first ion", "the second ion")[k])
        co = (1.6 + 6.66 * k - 0.3 * k, 2.6 - 0.3 * k)
        if k == 0:
            a = polar(co, 1.93, 0)
            balls = [a, polar(a, 1.45, 60), polar(a, 1.45, -60)]
            line(co, a, 193, 1)
            line(a, balls[1], 123, -1)
            line(a, balls[2], 123, 1)
        else:
            a = polar(co, 1.91, 30)
            b = polar(a, 1.5, -28)
            balls = [a, b, polar(b, 1.4, 37)]
            line(co, a, 191, 1)
            line(a, b, 129, 1)
            line(b, balls[2], 120, -1)
        for p in balls:
            c.circle(p, 0.3, fill="#CBD5E1", color=GREY, width=1.2)
        metal(c, co, "Co", r=0.36)
        c.text((3.4 + 6.66 * k, 0.4), r"\strut five ammonia are not drawn", gap=0, color="mutedtext", size="footnotesize")
