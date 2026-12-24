"""F7, Chapter 4, fig:mtb-each-once. The table of ammonia with one mistake: a move stands twice in a row."""

from _f7 import page
from _f7_04 import SIX, grid, product

from chb.figlib import WIDE, figure


@figure("f7-04-each-once-in-a-row", size=(WIDE, 2.35), kind="drawing",
        alt="The table of the six moves of ammonia with a mistake. In the row sigma 2 the mirror sigma 1 stands twice, in the columns C 3 and C 3 squared. Both boxes have a red ring. The row and the two columns are shaded. In the column C 3 the mirror sigma 1 stands twice too, and in the column C 3 squared only once.")
def once(c):
    page(c, WIDE, 2.35)
    entries = product(SIX)
    entries[4][1] = "s1"
    twice = [(4, j) for j in range(6) if entries[4].count(entries[4][j]) == 2]
    assert twice == [(4, 1), (4, 2)]
    columns = [[entries[i][j] for i in range(6)] for j in (1, 2)]
    assert columns[0].count("s1") == 2 and columns[1].count("s1") == 1 and "s3" not in entries[4]
    grid(c, 2.6, 5.75, SIX, entries, 0.78, shade=lambda i, j, n: "#FDE68A" if i == 4 else "#EEF2F7" if j in (1, 2) else None, wrong=twice)
