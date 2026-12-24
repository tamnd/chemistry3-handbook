"""F7, Chapter 4, fig:mtb-three-boxes. For the check: the table of ammonia with three empty boxes."""

from _f7 import page
from _f7_04 import SIX, grid, product, then

from chb.figlib import WIDE, figure

EMPTY = [(3, 1), (1, 4), (4, 5)]


@figure("f7-04-check-three-boxes", size=(WIDE, 2.35), kind="drawing",
        alt="The table of the six moves of ammonia. Three boxes hold a question mark: the row sigma 1 with the column C 3, the row C 3 with the column sigma 2, and the row sigma 2 with the column sigma 3.")
def boxes(c):
    page(c, WIDE, 2.35)
    assert [then(SIX[i], SIX[j]) for i, j in EMPTY] == ["s2", "s1", "C3"]
    box = grid(c, 2.6, 5.75, SIX, product(SIX), 0.78, shade=lambda i, j, n: None, hidden=EMPTY)
    for i, j in EMPTY:
        x, y = box(i, j)
        c.path([(x - 0.39, y - 0.39), (x + 0.39, y - 0.39), (x + 0.39, y + 0.39), (x - 0.39, y + 0.39)], closed=True, color="ink", fill="#FEF3C7", width=1.0)
        c.text((x, y), "?", tick=True)
