"""P7, Chapter 13, fig:pwr-wrong-stores-electrons. A battery is no store of electrons."""

from _p7_13 import MARK, STRUT, bead, box, electron, page

from chb.figlib import FULL, figure

FULL_CELL, EMPTY_CELL = (6, 0), (0, 6)
ELECTRONS = 12


def places(n, x0, y0, cols, dx, dy):
    return [(x0 + dx * (k % cols), y0 + dy * (k // cols)) for k in range(n)]


@figure("p7-13-wrong-stores-electrons", size=(FULL, 2.8), kind="drawing",
        alt="Left, crossed out: a box with many electrons and a second box with only two. Right: a full cell and an empty cell, each with two halves. Each cell has twelve electrons. In the full cell six balls of lithium are in the left half, and in the empty cell all six are in the right half.")
def stores(c):
    page(c, FULL, 2.8)
    c.text((2.2, 6.4), STRUT + r"\textbf{wrong}")
    c.text((9.2, 6.4), STRUT + r"\textbf{the count}")
    for n, y, words in ((12, 3.7, "full"), (2, 0.8, "empty")):
        box(c, 0.9, y, 3.5, y + 2.0)
        for p in places(n, 1.25, y + 0.35, 4, 0.63, 0.63):
            electron(c, *p, 0.15)
        c.text((4.25, y + 1.0), STRUT + words)
    c.segment((0.6, 0.55), (3.8, 5.95), color="#B91C1C", width=2.6, layer=MARK)
    c.segment((0.6, 5.95), (3.8, 0.55), color="#B91C1C", width=2.6, layer=MARK)
    c.segment((5.1, 0.6), (5.1, 6.5), color="muted", width=0.6)
    for (left, right), y, words in ((FULL_CELL, 3.7, "full"), (EMPTY_CELL, 0.8, "empty")):
        assert left + right == 6
        for x, n in ((5.7, left), (8.7, right)):
            box(c, x, y, x + 2.8, y + 2.0)
            for p in places(6, x + 0.35, y + 0.4, 6, 0.42, 0.5):
                electron(c, *p, 0.14)
            for p in places(n, x + 0.6, y + 1.05, 3, 0.8, 0.5):
                bead(c, *p, 0.17)
        c.segment((8.5, y), (8.7, y), color="muted", width=0.6)
        c.segment((8.5, y + 2.0), (8.7, y + 2.0), color="muted", width=0.6)
        c.text((11.7, y + 1.35), STRUT + words, pos="right", gap=0)
        c.text((11.7, y + 0.6), STRUT + f"{ELECTRONS}", pos="right", gap=0)
        electron(c, 12.45, y + 0.6, 0.14)
    c.text((7.1, 0.35), STRUT + "graphite")
    c.text((10.1, 0.35), STRUT + "oxide")
