"""P5, Chapter 9, fig:cfl-check-chains. Four molecules as rows of bonds, for a question."""

from _p5_09 import FULL, figure, page, say
from _rows_09 import row

H = 1.75


@figure("p5-09-check-order-the-chains", size=(FULL, H), kind="structure",
        alt="Four rows of bonds. Row 1 has 4 double bonds by turns with single bonds. Row 2 has 11 double bonds by turns with single bonds. Row 3 has 6 double bonds by turns with single bonds, then three single bonds, then 5 double bonds by turns. Row 4 has 8 double bonds by turns with single bonds.")
def draw(c):
    page(c, FULL, H)
    turns = lambda q: (2, 1) * (q - 1) + (2,)  # noqa: E731
    for k, bonds in enumerate((turns(4), turns(11), turns(6) + (1, 1, 1) + turns(5), turns(8))):
        y = 3.85 - 1.05 * k
        say(c, 0.5, y, str(k + 1), size="")
        row(c, 1.2, y, bonds, 0.44, 0.54)
