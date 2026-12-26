"""M1, Chapter 12, fig:rop-opening. Nylon 6,6 from two molecules and nylon 6 from one ring."""

from _m1_12 import FULL, GREY, ONE, TWO, W, dots, figure, page, panel, piece, shape, words

HALF = {"6,6": ["N", "C", "C", "C", "C", "C", "C", "N", "CO", "C", "C", "C", "C", "CO"], "6": ["N", "C", "C", "C", "C", "C", "CO"] * 2}


@figure("m1-12-opening-two-roads-to-nylon", size=(FULL, 2.75), kind="mechanism",
        alt="Two rows. Above, a diamine and a diacid join to a piece of nylon 6,6, and water leaves. Below, a ring of seven atoms with an amide opens and becomes a piece of nylon 6, and nothing leaves. The two pieces of chain look nearly the same.")
def f(c):
    page(c, FULL, 2.75)
    for y0, y1, colour, name in ((3.65, 6.9, TWO, "two molecules"), (0.1, 3.45, ONE, "one ring")):
        panel(c, 0.05, y0, W - 0.05, y1, colour, 0.95)
        words(c, 0.3, y1 - 0.4, r"\textbf{" + name + "}", colour, "right")
    shape(c, "hexane-1-6-diamine", 2.15, 5.55, bond=0.42)
    words(c, 4.1, 5.0, "+", GREY)
    shape(c, "hexanedioic-acid", 2.75, 4.45, bond=0.42)
    c.arrow((5.45, 5.0), (7.0, 5.0), color="ink", width=1.3)
    words(c, 6.2, 5.35, "water leaves", GREY)
    shape(c, "caprolactam", 2.6, 1.75, bond=0.55)
    c.arrow((5.45, 1.6), (7.0, 1.6), color="ink", width=1.3)
    words(c, 6.2, 1.95, "nothing leaves", GREY)
    for y, key in ((5.05, "6,6"), (1.65, "6")):
        _, at = piece(c, HALF[key], 7.55, y, bond=0.4)
        n = len(HALF[key])
        dots(c, at(-1), -1, 2)
        dots(c, at(n), 1, 2)
        words(c, 10.3, y - 1.05, "a piece of nylon " + key)
