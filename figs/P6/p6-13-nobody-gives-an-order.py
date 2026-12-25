"""P6, Chapter 13, fig:nei-nobody-orders. The same square with the same neighbours, in a cold and in a warm sheet."""

from _p6_13 import (
    ENERGY,
    FULL,
    GREY,
    MANY,
    MARK,
    SMALL,
    cell,
    large,
    page,
    sheet,
    words,
)
from chb.figlib import figure


def cut(rows, first):
    """A window with a dark square in its middle that has one light neighbour, the one on its right."""
    for r in range(first, 85):
        for k in range(3, 85):
            y, x = r + 7, k + 7
            if rows[y][x] + rows[y - 1][x] + rows[y + 1][x] + rows[y][x - 1] + rows[y][x + 1] == "####.":
                return ["".join(rows[r + i][k:k + 14]) for i in range(14)]
    raise AssertionError


@figure("p6-13-nobody-gives-an-order", size=(FULL, 2.9), kind="drawing",
        alt="Two cut-outs of 14 times 14 squares. At kT = 2.0 nearly all are dark, at 3.5 dark and light are mixed. In both a dark "
            "square with three dark neighbours and a light one is marked and drawn large beside the cut-out. In both cases three "
            "agree, and the turn costs 4.")
def f(c):
    page(c, FULL, 2.9)
    a = 0.29
    for x0, t, first in ((0.25, 2.0, 40), (7.0, 3.5, 40)):
        rows, y0 = cut(large(t), first), 1.95
        sheet(c, x0, y0, a, [1 if v == "#" else -1 for v in "".join(rows)], n=14, width=0.3)
        x, y = x0 + 7 * a, y0 + 6 * a
        c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, color=MANY, width=2.4, layer=MARK)
        words(c, x0 + 7 * a, 6.6, rf"$kT = {t}\,\varepsilon_\mathrm{{n}}$")
        b, u, v = 0.55, x0 + 14 * a + 1.15, y0 + 7 * a
        for du, dv, dark in ((0, 1, True), (-1, 0, True), (1, 0, False), (0, -1, True), (0, 0, True)):
            cell(c, u + b * du - b / 2, v + b * dv - b / 2, b, dark, edge=GREY if du or dv else MANY, width=0.6 if du or dv else 2.4)
        words(c, u, v - 1.25, "3 agree", size=SMALL)
    words(c, 6.73, 1.15, r"the same place in both: a turn costs $4\,\varepsilon_\mathrm{n}$", color=ENERGY)
    words(c, 6.73, 0.5, "at this place nothing shows which sheet it is", color=GREY, size=SMALL)
