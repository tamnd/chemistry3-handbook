"""P1, Chapter 12, fig:mag-mixing-s-and-p. An s wave and a p wave of one atom, added and subtracted."""

from _p1_12 import body, in_front

from chb.figlib import FULL, figure

assert round(100 * in_front(0.5)) == 93


@figure("p1-12-mixing-s-and-p", size=(FULL, 2.5), kind="orbital",
        alt="Two rows. A ball plus a p orbital with its plus side to the right gives an orbital with a large lobe to the "
            "right and a small one to the left. A ball minus the same p orbital gives the mirror image, with the large "
            "lobe to the left.")
def mixing(c):
    c.fixed = 1.0
    k = 0.5
    for y, sign in ((0, 1), (-2.7, -1)):
        body(c, (0, y), 1.0, (0, 1, 0), k)
        c.text((1.05, y), "+" if sign > 0 else "−", pos="center")
        body(c, (3.2, y), 0.0, (1, 0, 0), k)
        c.text((5.3, y), "=", pos="center")
        body(c, (7.0 if sign > 0 else 8.2, y), 0.5, (sign, 0, 0), k)
        c.text((9.3, y), "points right" if sign > 0 else "points left", pos="right", gap=2)
    for x, words in ((0, r"2\mathrm{s}"), (3.2, r"2\mathrm{p}"), (7.6, r"\text{a mix}")):
        c.label((x, 1.05), words, pos="above", gap=2)
