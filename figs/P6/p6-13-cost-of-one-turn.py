"""P6, Chapter 13, fig:nei-cost-of-turn. The five costs of the turn of one square."""

from _p6_13 import ENERGY, FULL, GREY, MANY, SMALL, STORE, cell, page, words
from chb.figlib import figure


@figure("p6-13-cost-of-one-turn", size=(FULL, 2.2), kind="drawing",
        alt="Five crosses of five squares with a dark one in the middle. With 4, 3, 2, 1 and 0 dark neighbours the turn costs 8, 4, "
            "0, minus 4 and minus 8.")
def f(c):
    page(c, FULL, 2.2)
    a = 0.68
    for i, n in enumerate((4, 3, 2, 1, 0)):
        x, y = 1.4 + 2.62 * i, 3.75
        for j, (u, v) in enumerate(((0, 1), (1, 0), (0, -1), (-1, 0))):
            cell(c, x + a * u - a / 2, y + a * v - a / 2, a, j < n)
        cell(c, x - a / 2, y - a / 2, a, True, edge=MANY, width=2.6)
        e = 4 * n - 8
        s = f"$+{e}$" if e > 0 else f"$-{-e}$" if e else "0"
        words(c, x, 2.05, f"{n} agree", size=SMALL)
        words(c, x, 1.35, s, color=ENERGY if e > 0 else STORE)
    words(c, 0.3, 0.55, r"cost of the turn in $\varepsilon_\mathrm{n}$: plus from the store, minus to the store", pos="right", color=GREY, size=SMALL)
