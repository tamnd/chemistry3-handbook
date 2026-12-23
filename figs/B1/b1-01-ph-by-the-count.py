"""B1, Chapter 1, fig:cel-ph. The free protons in the model bacterium at pH 7.2, 7.5 and 7.8."""

from _b1 import STRUT, page
from _b1_01 import protons, rod
from _b1_numbers import CELL, copies

from chb.figlib import FULL, figure

ROWS = [(7.2, 34), (7.5, 17), (7.8, 9)]
for ph, n in ROWS:
    assert round(copies(10 ** -ph, CELL["inside"] * 1e-15)) == n


@figure("b1-01-ph-by-the-count", size=(FULL, 1.45), kind="particles",
        alt="Three rods of one size with dots for the free protons. pH 7.2: 34 dots. pH 7.5: 17 dots. pH 7.8: 9 dots.")
def f(c):
    page(c, FULL, 1.45)
    long, wide = 4.1, 2.05
    places = protons(34, long, wide, seed=4, edge=0.14)
    for k, (ph, n) in enumerate(ROWS):
        x, y = 2.2 + 4.53 * k, 1.95
        rod(c, x, y, long, wide, "#EEF5FB", "ink", width=1.2)
        for a, b in places[:n]:
            c.circle((x + a, y + b), 0.07, fill="ink", color=None)
        c.text((x, 3.3), STRUT + f"pH {ph}")
        c.text((x, 0.45), STRUT + f"{n} free protons")
