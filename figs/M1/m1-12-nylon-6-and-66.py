"""M1, Chapter 12, fig:rop-nylons. The direction of the amide in nylon 6 and in nylon 6,6."""

from _m1_12 import FULL, GREY, ONE, TWO, W, brackets, figure, page, piece, words

ROWS = (("nylon 6", ["N", "C", "C", "C", "C", "C", "CO"] * 2 + ["N"], ((6, 7), (13, 14)), (0, 6), "218 °C"),
        ("nylon 6,6", ["CO", "N", "C", "C", "C", "C", "C", "C", "N", "CO", "C", "C", "C", "C", "CO"], ((0, 1), (9, 8)), (1, 14), "264 °C"))


@figure("m1-12-nylon-6-and-66", size=(FULL, 3.1), kind="mechanism",
        alt="Pieces of two chains. In nylon 6 the unit has one NH and one CO, and both arrows from N to C=O point to the left. In nylon 6,6 the unit has two NH and two CO, and the arrows point against each other. Melting points 218 and 264 degrees Celsius.")
def f(c):
    page(c, FULL, 3.1)
    for (name, tokens, amides, (a, b), melts), y in zip(ROWS, (5.95, 2.15), strict=True):
        words(c, 0.1, y + 1.45, r"\textbf{" + name + "}", "ink", "right")
        words(c, W - 0.1, y + 1.45, "melts at " + melts, GREY, "left")
        _, at = piece(c, tokens, 0.85, y, bond=0.8)
        left, right = at(a)[0] - 0.36, at(b)[0] + 0.36
        brackets(c, left, y - 1.25, right, y + 1.2)
        for i, j in amides:
            co, n = (i, j) if tokens[i] == "CO" else (j, i)
            p, q = at(n), at(co)
            colour = ONE if q[0] < p[0] else TWO
            m, s = (p[0] + q[0]) / 2, 0.55 if q[0] > p[0] else -0.55
            c.arrow((m - s, y - 1.8), (m + s, y - 1.8), color=colour, width=2.2)
            words(c, m - 1.45 * s, y - 1.8, "N", colour)
            words(c, m + 1.6 * s, y - 1.8, "CO", colour)
