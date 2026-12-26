"""S15, Chapter 5, fig:pct-two-fertilizers. 100 g of urea and 100 g of ammonium sulfate as squares of 100 parts, with the nitrogen dark."""

from _s15 import TWO, page
from _s15_05 import hundred, shares, words

from chb.figlib import FULL, figure, tint

UREA = shares({"C": 1, "O": 1, "N": 2, "H": 4})["N"]
SULFATE = shares({"N": 2, "H": 8, "S": 1, "O": 4})["N"]
assert (f"{UREA:.1f}", f"{SULFATE:.1f}") == ("46.7", "21.2")


@figure("s15-05-two-fertilizers", size=(FULL, 1.5), kind="drawing",
        alt="Two squares of 100 small squares, each small square is 1 g. Urea: 46.7 of the squares are dark, the nitrogen. Ammonium sulfate: 21.2 squares are dark.")
def f(c):
    page(c, FULL, 1.5)
    for x, p, name, tex in ((0.2, 46.7, "urea", r"$\mathrm{CO(NH_2)_2}$"), (6.9, 21.2, "ammonium sulfate", r"$\mathrm{(NH_4)_2SO_4}$")):
        hundred(c, x, 0.2, 3.3, [(p, tint(TWO, 0.25)), (100 - p, tint(TWO, 0.92))])
        words(c, x + 3.55, 3.0, [name, tex], pos="right", gap=0, step=0.52)
        words(c, x + 3.55, 1.3, [f"{p} g", "of nitrogen"], pos="right", gap=0, step=0.45)
