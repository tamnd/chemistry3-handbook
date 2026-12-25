"""P6, Chapter 13, fig:nei-check-step. Four squares with a letter for the reader to decide."""

from _p6_13 import FULL, MARK, around, marks, page, sheet, words
from chb.figlib import figure


@figure("p6-13-check-which-step", size=(0.8 * FULL, 2.2), kind="drawing",
        alt="A grid of four rows with joined edges. Rows: dark, dark, dark, light; dark, light, dark, light; dark, dark, dark, "
            "light; dark, dark, dark, light. P is in row 2, column 2; Q in row 1, column 1; R in row 2, column 1; S in row 4, "
            "column 2.")
def f(c):
    page(c, 0.8 * FULL, 2.2)
    s = marks(("DDDL", "DLDL", "DDDL", "DDDL"))
    a = 1.15
    x0, y0 = 0.4 * 2.54 * FULL - 2 * a, 0.45
    sheet(c, x0, y0, a, s)
    cost = {}
    for name, r, k in (("P", 2, 2), ("Q", 1, 1), ("R", 2, 1), ("S", 4, 2)):
        i = 4 * (r - 1) + k - 1
        cost[name] = 2 * s[i] * sum(s[j] for j in around(i))
        x, y = x0 + a * (k - 0.5), y0 + a * (4.5 - r)
        c.circle((x, y), 0.32, color="ink", fill="white", width=0.8, layer=MARK)
        words(c, x, y, name)
    assert cost == {"P": -8, "Q": 4, "R": 0, "S": 8}
