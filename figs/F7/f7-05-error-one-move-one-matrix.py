"""F7, Chapter 5, fig:mtx-error-one. One turn, asked twice, with a tag over the columns of each matrix."""

from _f7 import TURN, around, page
from _f7_05 import ATOM, DARK, PAPER, TEX, TWO, X, Y, ammonia, matrix, square

from chb.figlib import FULL, figure


@figure("f7-05-error-one-move-one-matrix", size=(FULL, 2.0), kind="drawing",
        alt="In the middle ammonia from above with a bent arrow for the turn C 3. From it a line goes to the left, to a square of four numbers with the tag: arrows, x, y. Another line goes to the right, to a square of nine numbers with the tag: atoms, H1, H2, H3.")
def twice(c):
    page(c, FULL, 2.0)
    at = (6.4, 2.35)
    ammonia(c, at, 0.95, 0, 0.23)
    around(c, at, 0.55, 8, 104, TURN)
    c.label((at[0], 4.35), TEX["C3"], pos="center", color=TURN)
    for x, half, m, words, heads, cell, columns in ((2.3, 1.25, TWO["C3"], "arrows", ("x", "y"), (1.0, 0.85), (X, Y)),
                                                    (11.0, 1.5, ATOM["C3"], "atoms", (r"\mathrm{H}_1", r"\mathrm{H}_2", r"\mathrm{H}_3"), (0.8, 0.62), ())):
        square(c, (x - half, 3.05), (x + half, 4.55), color=DARK, fill=PAPER, width=0.8)
        c.text((x, 4.25), words, size="small")
        matrix(c, (x, 1.95), m, cell=cell, heads=("",) * len(heads), columns=columns)
        for j, word in enumerate(heads):
            c.label((x + (j - (len(heads) - 1) / 2) * cell[0], 3.5), word, pos="center", size="small", color=columns[j] if columns else "ink")
    c.arrow((4.9, 2.35), (4.0, 2.35), color="muted", width=1.2)
    c.arrow((8.1, 2.35), (9.0, 2.35), color="muted", width=1.2)
