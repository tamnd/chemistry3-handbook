"""Q1, Chapter 9, fig:nud-summary. The four pictures of the chapter."""

from _q1_09 import FIELD, FULL, GAIN, GREY, INK, KINETIC, PLUS, SQUARE, TOTAL, frame, lean, level, line, page, psi, text, under, walls

from chb.figlib import figure

H = 2.4


@figure("q1-09-summary-small", size=(FULL, H), kind="graph",
        alt="Four small pictures. A round cloud in a box with a floor that rises. Two levels, and two arrows that push them apart. An atom whose cloud has moved against an arrow of the field. Two straight lines that open from one point like scissors.")
def small(c):
    page(c, FULL, H)
    x0 = 0.45
    walls(c, x0, x0 + 2.4, 1.7, 5.2, 0.12, floor=False)
    c.path([(x0, 1.7), (x0 + 2.4, 1.7), (x0 + 2.4, 2.2)], closed=True, color=KINETIC, width=0.9, fill="#F3D3DA")
    f = frame(c, (0, 1), (0, 2.2), (x0, 2.2, x0 + 2.4, 4.9))
    under(c, f, lambda x: psi(1, x) ** 2, 0, 1, SQUARE, 0.8)
    line(c, f, lambda x: psi(1, x) ** 2, 0, 1, SQUARE, 1.7)
    x0 = 3.95
    for y, s, col in ((2.7, -1, GAIN), (4.2, 1, KINETIC)):
        level(c, x0, x0 + 2.2, y, GREY, 1.6, "dashed")
        level(c, x0, x0 + 2.2, y + 0.55 * s, col, 2.2)
        c.arrow((x0 + 1.1, y + 0.06 * s), (x0 + 1.1, y + 0.48 * s), color=col, width=1.6)
    lean(c, 8.45, 3.2, 1.05, -0.3, 0, charge=False)
    c.arrow((7.6, 4.85), (9.3, 4.85), color=FIELD, width=1.7)
    g = frame(c, (0, 1), (-1, 1), (10.9, 1.8, 13.0, 4.9))
    c.arrow(g(0, 0), (13.25, g(0, 0)[1]), color=GREY, width=0.8)
    line(c, g, lambda x: 0.85 * x, 0, 1, PLUS, 2.0)
    line(c, g, lambda x: -0.85 * x, 0, 1, TOTAL, 2.0)
    for x, one, two in ((1.65, "first order:", "the old cloud"), (5.05, "second order:", "levels push"), (8.45, "a round atom", "leans"), (11.95, "equal levels", "part at once")):
        text(c, x, 1.05, one, INK)
        text(c, x, 0.5, two, INK)
