"""B1, Chapter 4, fig:pep-check-errors. A helix laid out flat with five hydrogen bonds, of which two are wrong."""

from _b1 import page
from _b1_04 import arc, dotted, ladder
from chb.figlib import FULL, figure


@figure("b1-04-check-find-errors", size=(FULL, 2.6), kind="structure",
        alt="Ten residues in a row with numbers, each with an H and an O above and a side chain R below. Dotted arcs above go from the O of 1 to the H of 5, from the "
            "O of 2 to the H of 6, from the O of 3 to the H of 10, and from the O of 4 to the H of 8. One dotted arc below goes from the side chain of 5 "
            "to the side chain of 9.")
def draw(c):
    page(c, FULL, 2.6)
    at = ladder(c, 10, 1.1, 2.45, 1.25, [(1, 5), (2, 6), (3, 10), (4, 8)], sides=True, high=2.2)
    p, q = at[5, "R"], at[9, "R"]
    dotted(c, arc((p[0], p[1] - 0.25), (q[0], q[1] - 0.25), -0.95))
