"""S15, Chapter 7, fig:run-five-cups. Five cups with 50 mL of vinegar and one to five grams of soda, and the grams of gas."""

from _s15 import MARK, STRUT, open_cup, page
from _s15_07 import CORNER, gas

from chb.figlib import FULL, figure

GAS = [f"{gas(g):.2f}" for g in (1, 2, 3, 4, 5)]
assert GAS == ["0.52", "1.05", "1.57", "1.84", "1.84"] and 3 < CORNER < 4


@figure("s15-07-five-cups", size=(FULL, 2.1), kind="drawing",
        alt="Five open cups with 50 mL of vinegar each. Over them heaps of soda that grow: 1, 2, 3, 4 and 5 g. Below stands the mass of the gas: 0.52, 1.05, 1.57, 1.84 and 1.84 g.")
def f(c):
    page(c, FULL, 2.1)
    for k in range(5):
        x = 1.75 + 2.5 * k
        w = 0.4 * (k + 1) ** 0.333
        c.path([(x - w, 3.9), (x - 0.45 * w, 3.9 + 0.75 * w), (x, 3.9 + 1.05 * w), (x + 0.5 * w, 3.9 + 0.7 * w), (x + w, 3.9)], closed=True, width=0.7, fill="white")
        c.text((x, 4.95), STRUT + f"{k + 1} g")
        c.arrow((x, 3.75), (x, 3.05), color=MARK, width=1.1)
        open_cup(c, x, 1.55, 2.0, 1.2, 0.45)
        c.text((x, 1.1), STRUT + "50 mL")
        c.text((x, 0.45), STRUT + GAS[k] + " g", color=MARK)
