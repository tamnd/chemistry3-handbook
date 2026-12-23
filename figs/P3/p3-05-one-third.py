"""P3, Chapter 5, fig:low-one-third. The curve a T^2 in its box: one third of the box lies under it."""

from _p3_05 import ENTROPY, curve, draw, page, physics, rect, tint, under, words

from chb.figlib import WIDE, figure


@figure("p3-05-one-third", size=(WIDE, 2.8), aspect="auto", kind="graph",
        alt="A box from 0 to T with the height heat capacity over T. A curve starts flat in the lower left corner and ends in the upper right corner. The area under it is marked with one third, and the "
            "part over it with two thirds.")
def third(c):
    page(c, WIDE, 2.8)
    f = physics.Frame(c, (0, 1), (0, 1), box=(1.9, 1.2, 9.4, 6.4))
    pts = curve(lambda x: x * x, 0, 1, 200)
    area = sum((q[0] - p[0]) * (p[1] + q[1]) / 2 for p, q in zip(pts, pts[1:]))
    assert abs(area - 1 / 3) < 1e-4
    a, b = f(0, 0), f(1, 1)
    rect(c, a[0], a[1], b[0], b[1], "#F7F2F8", "muted", 0.8, "dashed")
    under(c, f, pts, tint(ENTROPY, 0.6))
    f.axes("", "", "", "", xticks=(), yticks=(), over=0.5)
    draw(c, f, pts, ENTROPY, 2.0)
    words(c, *f(0.76, 0.2), r"$\frac{1}{3}\,C_p$")
    words(c, *f(0.33, 0.6), r"$\frac{2}{3}\,C_p$", "mutedtext")
    words(c, a[0], 0.75, "$0$")
    words(c, b[0], 0.75, "$T$")
    words(c, 5.6, 0.4, "temperature", "mutedtext")
    words(c, 1.7, b[1], r"$C_p/T$", pos="left")
    words(c, *f(0.52, 0.42), r"$aT^2$", ENTROPY)
