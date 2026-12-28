"""M2, Chapter 8, fig:mse-why-two. Pairs are made with the price of one gap, and an electron and an electron hole must meet to vanish."""

from _m2_08 import ELECTRON, FULL, HOLE, dot, figure, page, rungs, say


@figure("m2-08-why-the-two", size=(FULL, 2.6), kind="graph",
        alt="Two pictures of a lower and an upper band. Left: an electron jumps up, and the text says that one jump costs the whole gap. Right: three electrons above and three electron "
            "holes below, one electron falls into an electron hole, and the text says that two have to meet, n times n.")
def two(c):
    page(c, FULL, 2.6)
    for x in (3.3, 10.1):
        rungs(c, x, 4.2, 1.3, 2.4, 1, n=6)
        rungs(c, x, 4.2, 4.2, 5.3, 0, n=6)
    say(c, 3.3, 6.0, "pairs are made")
    say(c, 10.1, 6.0, "pairs vanish")
    c.path([(2.4, 2.45), (2.4, 4.15)], color=ELECTRON, width=1.4, arrow="->")
    dot(c, 2.4, 4.3)
    dot(c, 2.4, 2.31, HOLE)
    say(c, 2.6, 3.5, "one jump over", "the whole gap", pos="right")
    for x in (8.6, 9.7, 11.6):
        dot(c, x, 4.3)
    for x in (8.6, 10.4, 11.4):
        dot(c, x, 2.31, HOLE)
    c.path([(8.6, 4.13), (8.6, 2.5)], color=ELECTRON, width=1.4, arrow="->")
    say(c, 8.85, 3.5, "one of $n$ electrons meets", "one of $n$ electron holes", pos="right")
    c.label((3.3, 0.7), r"\mathrm{e}^{-E_\mathrm{g}/k_\mathrm{B}T}", pos="center")
    c.label((10.1, 0.7), r"n \times n", pos="center")
    say(c, 6.7, 0.7, "in balance")
