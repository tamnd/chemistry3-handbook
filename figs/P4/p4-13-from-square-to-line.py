"""P4, Chapter 13, fig:jum-from-square-to-line. The product as an area with two strips and a corner."""

from _p4_13 import FORMED, FULL, GREY, HIDDEN, USED, lines, page, tint

from chb.figlib import figure

A, B, X = 1.0, 0.8, 0.15                               # x is 15 percent of [A]


@figure("p4-13-from-square-to-line", size=(FULL, 2.65), kind="drawing",
        alt="A rectangle with the sides A and B has a thin strip of the width x at its right side and one at its top. Where the strips cross is a tiny square x times x. Beside it "
            "stand the words: the strips are the law, the corner is dropped.")
def area(c):
    page(c, FULL, 2.65)
    s, x0, y0 = 4.3, 1.4, 0.95
    a, b, x = s * A, s * B, s * X
    for p, q, w, h, colour, k in ((0, 0, a, b, GREY, 0.85), (a, 0, x, b, USED, 0.6), (0, b, a, x, FORMED, 0.6), (a, b, x, x, HIDDEN, 0.3)):
        c.polygon([(x0 + p, y0 + q), (x0 + p + w, y0 + q), (x0 + p + w, y0 + q + h), (x0 + p, y0 + q + h)], fill=tint(colour, k), color=colour, width=1.0)
    c.label((x0 + a / 2, y0 + b / 2), "[\\mathrm{A}][\\mathrm{B}]", pos="center")
    c.label((x0 + a / 2, y0 - 0.4), "[\\mathrm{A}]", pos="center")
    c.label((x0 + a + x / 2, y0 - 0.4), "x", pos="center")
    c.label((x0 - 0.5, y0 + b / 2), "[\\mathrm{B}]", pos="center")
    c.label((x0 - 0.35, y0 + b + x / 2), "x", pos="center")
    c.label((x0 + a / 2, y0 + b + x / 2), "[\\mathrm{A}]\\,x", pos="center")
    c.segment((x0 + a + x / 2, y0 + b / 2), (7.4, y0 + b / 2), color=USED, width=0.8)
    c.label((7.5, y0 + b / 2), "[\\mathrm{B}]\\,x", pos="right", gap=0, color=USED)
    c.segment((x0 + a + x / 2, y0 + b + x / 2), (7.4, y0 + b + x / 2), color=HIDDEN, width=0.8)
    c.label((7.5, y0 + b + x / 2), "x^2", pos="right", gap=0, color=HIDDEN)
    lines(c, 9.0, y0 + b / 2, "both strips together:", "$([\\mathrm{A}] + [\\mathrm{B}])\\,x$, the law", pos="right")
    lines(c, 9.0, y0 + b + x / 2 + 0.2, "the corner:", "we drop it", pos="right")
