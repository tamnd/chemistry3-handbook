"""M1, Chapter 12, fig:rop-pairs. Two double bonds change their partners."""

from _m1_12 import FULL, GREY, MARK, ONE, TWO, figure, page, tint, words


def pair(c, x, y, a, b, d=0.75):
    for dy in (-0.07, 0.07):
        c.segment((x - d, y + dy), (x + d, y + dy), color="ink", width=1.3)
    for s, k in ((-1, a), (1, b)):
        colour = ONE if k == "a" else TWO
        c.segment((x + s * d, y), (x + s * (d + 0.95), y + 0.4 * s), color=colour, width=1.8)
        c.circle((x + s * d, y), 0.24, fill=tint(colour, 0.75), color=colour, width=1.4, layer=MARK)
        words(c, x + s * d, y, "C", colour)


@figure("m1-12-pairs-change-partners", size=(FULL, 1.35), kind="mechanism",
        alt="Left, two molecules with a double bond: one with two blue halves, one with two orange halves. An arrow in both directions. Right, two molecules, each with one blue and one orange half.")
def f(c):
    page(c, FULL, 1.35)
    for x, rows in ((2.7, ("aa", "bb")), (10.7, ("ab", "ab"))):
        for k, (a, b) in enumerate(rows):
            pair(c, x, 2.65 - 1.25 * k, a, b)
    c.arrow((6.0, 2.15), (7.4, 2.15), color="ink", width=1.3)
    c.arrow((7.4, 1.9), (6.0, 1.9), color="ink", width=1.3)
    words(c, 2.7, 0.35, "each with its like", GREY)
    words(c, 10.7, 0.35, "two mixed pairs", GREY)
