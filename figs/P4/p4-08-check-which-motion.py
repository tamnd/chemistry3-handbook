"""P4, Chapter 8, fig:pas-check-which-motion. Four motions of three atoms in a row."""

from _p4_08 import FULL, WAY, ball, bond, card, page, text

from chb.figlib import figure

H = 2.0
MOTIONS = (("A", ((-0.55, 0), (0, 0), (0.55, 0))), ("B", ((0, 0.45), (0, -0.6), (0, 0.45))), ("C", ((0.55, 0), (0.55, 0), (0.55, 0))), ("D", ((-0.28, 0), (0.52, 0), (-0.28, 0))))


@figure("p4-08-check-which-motion", size=(FULL, H), kind="particles",
        alt="Four rows of three atoms, A to D, with arrows. A: the left atom goes to the left and the right one to the right. B: the outer atoms go up and the middle one down. C: all three go to the "
            "right. D: the middle atom goes to the right and the outer ones a little to the left.")
def which(c):
    page(c, FULL, H)
    for i, (name, ways) in enumerate(MOTIONS):
        x0, y0 = 0.05 + (i % 2) * 6.75, 2.6 - (i // 2) * 2.5
        card(c, x0, y0, x0 + 6.6, y0 + 2.35)
        text(c, x0 + 0.35, y0 + 1.95, name)
        y, xs = y0 + 1.15, (x0 + 1.6, x0 + 3.4, x0 + 5.2)
        bond(c, xs[0], xs[2], y, "muted", "dashed", 1.6)
        for x, (u, v) in zip(xs, ways, strict=True):
            ball(c, x, y, 0.28)
            if u or v:
                n = (u * u + v * v) ** 0.5
                p = (x + 0.34 * u / n, y + 0.34 * v / n)
                c.arrow(p, (p[0] + u, p[1] + v), color=WAY, width=1.8)
