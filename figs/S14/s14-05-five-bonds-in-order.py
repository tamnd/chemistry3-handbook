"""S14, Chapter 5, fig:une-five-bonds-in-order. Five bonds with hydrogen, the direction of the lean, and the difference as a bar."""

from _s14_05 import MARK, ball, delta, dots, lean, page, words
from chb.figlib import FULL, figure, tint

FIVE = sorted(("C", "O", "N", "F", "Cl"), key=lambda s: lean("H", s))
assert [(s, lean("H", s)) for s in FIVE] == [("C", 0.35), ("N", 0.84), ("Cl", 0.96), ("O", 1.24), ("F", 1.78)]


@figure("s14-05-five-bonds-in-order", size=(FULL, 2.6), kind="drawing",
        alt="Five rows. Each has a white H ball at the left, a second ball at the right and a small cloud of dots nearer to the second ball, and beside it a "
            "bar. C has 0.35, N has 0.84, Cl has 0.96, O has 1.24 and F has 1.78.")
def five(c):
    page(c, FULL, 2.6)
    k = 3.6
    words(c, (5.5, 6.25), "the difference", size="footnotesize", pos="right")
    for j, s in enumerate(FIVE):
        y = 5.45 - 1.12 * j
        p, q = (1.5, y), (3.4, y)
        ball(c, p, "H", 0.34)
        ball(c, q, s, 0.38)
        dots(c, 2.7, y, 0.12, 34, 3 + j, high=0.13)
        delta(c, (0.75, y), "+")
        delta(c, (4.2, y), "-")
        d = lean("H", s)
        c.path([(5.5, y - 0.27), (5.5 + k * d, y - 0.27), (5.5 + k * d, y + 0.27), (5.5, y + 0.27)], closed=True, fill=tint(MARK, 0.35), color=MARK, width=0.8)
        c.label((5.5 + k * d, y), f"{d:.2f}", pos="right", gap=4)
    c.segment((5.5, 0.55), (5.5, 5.95), color="ink", width=1.0)
