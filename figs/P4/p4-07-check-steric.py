"""P4, Chapter 7, fig:hit-check-steric. Three pairs for the check question: two atoms, an atom and a molecule, two molecules with one place each."""

from _p4_07 import FULL, INK, ONE, OTHER, SHAPE, ball, card, label, page

from chb.figlib import figure

H = 2.05


@figure("p4-07-check-steric", size=(FULL, H), kind="particles",
        alt="Three cards. In the first two round atoms run at each other. In the second an atom runs at a molecule of three atoms. In the third two large "
            "molecules run at each other, and each has one small marked place that must meet the other.")
def check_steric(c):
    page(c, FULL, H)
    y = 2.35
    for i, words in enumerate(("two atoms", "an atom and a small molecule", "one place on each")):
        x0 = 0.35 + 4.4 * i
        card(c, x0, 0.4, x0 + 4.05, 4.85)
        label(c, x0 + 2.02, 4.4, words, INK, "center")
        label(c, x0 + 0.35, 0.8, "abc"[i], INK, "center", size="")
    ball(c, 1.35, y, 0.42, ONE)
    ball(c, 3.4, y, 0.42, OTHER)
    ball(c, 5.65, y, 0.36, ONE)
    for u, v in ((7.75, y + 0.62), (7.75, y - 0.62), (7.42, y)):
        ball(c, u, v, 0.4, OTHER)
    for x, s, col in ((10.35, 1, ONE), (12.05, -1, OTHER)):
        for u, v in ((-0.35, 0.45), (-0.4, -0.4), (0.25, -0.65), (0.2, 0.62), (0.05, 0.0)):
            ball(c, x + s * u, y + v, 0.38, col)
    ball(c, 10.62, y + 1.0, 0.17, SHAPE, 0.0)
    ball(c, 11.75, y - 0.95, 0.17, SHAPE, 0.0)
    for a, b in (((1.85, y), (2.35, y)), ((6.1, y), (6.6, y)), ((10.95, y), (11.3, y))):
        c.arrow(a, b, color=INK, width=1.1)
