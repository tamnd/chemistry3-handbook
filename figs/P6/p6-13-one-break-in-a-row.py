"""P6, Chapter 13, fig:nei-one-break. A break in a row costs the same at each place."""

from _p6_13 import ENERGY, FULL, MANY, break_mark, cell, page, words
from chb.figlib import figure


@figure("p6-13-one-break-in-a-row", size=(FULL, 2.0), kind="drawing",
        alt="Three rows of fourteen squares. Each is dark on the left and light on the right, with one break: after 3, after 7 and "
            "after 11 squares. Each break costs the same.")
def f(c):
    page(c, FULL, 2.0)
    a = 0.62
    for i, k in enumerate((3, 7, 11)):
        y = 3.95 - 1.35 * i
        x0 = 0.3
        for j in range(14):
            cell(c, x0 + (a + 0.09) * j, y, a, j < k)
        x = x0 + (a + 0.09) * k - 0.045
        break_mark(c, x, y + a / 2, h=1.0)
        words(c, 10.55, y + a / 2, r"one break: $2\varepsilon_\mathrm{n}$", pos="right", color=ENERGY)
    words(c, 0.3, 0.45, "13 places for the break in this row", pos="right", color=MANY)
