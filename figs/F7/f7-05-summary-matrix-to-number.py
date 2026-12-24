"""F7, Chapter 5, fig:mtx-summary. One turn, two questions, two squares and two numbers."""

import numpy as np
from _f7 import TURN, around, page
from _f7_05 import ATOM, TWO, X, Y, ammonia, matrix, tint

from chb.figlib import FULL, figure


@figure("f7-05-summary-matrix-to-number", size=(FULL, 2.4), kind="drawing",
        alt="Left, ammonia from above with a bent arrow for the turn C 3. Two arrows lead from it. The upper one, with the words arrows x and y, leads to a square with minus one half twice on the diagonal, and then to the sum minus 1. The lower one, with the word atoms, leads to a square of nine numbers with zeros on the diagonal, and then to the sum 0.")
def summary(c):
    page(c, FULL, 2.4)
    at = (1.6, 3.05)
    ammonia(c, at, 0.95, 0, 0.23)
    around(c, at, 0.55, 8, 104, TURN)
    c.label((at[0], 5.0), "C_3", pos="center", color=TURN)

    def on(i, j):
        return tint(TURN, 0.82) if i == j else None

    for y, m, words, cell, total in ((4.55, TWO["C3"], "the arrows x and y", (1.0, 0.8), "sum -1"), (1.45, ATOM["C3"], "the three atoms", (0.8, 0.62), "sum 0")):
        c.arrow((2.95, 3.05 + (0.35 if y > 3 else -0.35)), (3.75, y), color="muted", width=1.2)
        c.text((5.4, y), words, size="small")
        matrix(c, (8.7, y), m, cell=cell, shade=on, columns=(X, Y) if len(m) == 2 else ())
        c.arrow((10.35, y), (11.15, y), color="muted", width=1.2)
        c.text((12.15, y), total.replace("-", "\N{MINUS SIGN}"))
        assert f"sum {round(np.trace(m))}" == total
