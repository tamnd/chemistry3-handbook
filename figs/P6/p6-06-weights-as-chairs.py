"""P6, Chapter 6, fig:oph-chairs. The states of the first four levels as chairs, turning times spins."""

from _p6_06 import EVEN, FULL, GREY, MANY, ODD, SMALL, page, words

from chb.figlib import figure


def chair(c, x, y, a, color):
    """A chair from the side, with its left lower corner at (x, y) and the width a."""
    c.path([(x, y + 1.7 * a), (x, y)], color=color, width=1.3)
    c.path([(x, y + 0.8 * a), (x + a, y + 0.8 * a), (x + a, y)], color=color, width=1.3)


@figure("p6-06-weights-as-chairs", size=(FULL, 3.0), kind="drawing",
        alt="Chairs in rows. J = 0: one row of one chair, 1. J = 1: three rows of three chairs, 9. J = 2: one row of five chairs, 5. "
            "J = 3: three rows of seven chairs, 21.")
def f(c):
    page(c, FULL, 3.0)
    a = 0.24
    for x, j in ((1.0, 0), (3.6, 1), (6.75, 2), (10.95, 3)):
        color = ODD if j % 2 else EVEN
        n = 2 * j + 1
        for row in range(3 if j % 2 else 1):
            for i in range(n):
                chair(c, x + 0.5 * (i - (n - 1) / 2) - a / 2, 2.15 + 1.0 * row, a, color)
        words(c, x, 1.55, f"$J={j}$", color=color)
        words(c, x, 1.05, rf"${n}\times{3 if j % 2 else 1}$", color=GREY)
        words(c, x, 0.45, str(n * (3 if j % 2 else 1)), color=MANY)
    words(c, 13.1, 6.9, "each row: one state of the spins", pos="left", size=SMALL, color=GREY)
    words(c, 13.1, 6.45, "each column: one state of the turning", pos="left", size=SMALL, color=GREY)
    words(c, 13.1, 5.35, "odd $J$: three rows, even $J$: one row", pos="left", size=SMALL, color=GREY)
