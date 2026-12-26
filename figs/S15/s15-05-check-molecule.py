"""S15, Chapter 5, fig:pct-check-molecule. The bar of 284 g/mol and one unit of P2O5."""

from _s15 import page
from _s15_05 import hue, molar, words

from chb.figlib import WIDE, figure

UNIT = molar({"P": 2, "O": 5})
assert round(UNIT) == 142
CM = 9.6 / 284


@figure("s15-05-check-molecule", size=(WIDE, 1.05), kind="drawing",
        alt="A long bar: the whole molecule, 284 g/mol. Under it a shorter bar, one unit of P2O5, with the length of 142 g and a question mark for its mass.")
def f(c):
    page(c, WIDE, 1.05)
    for y, m, t in ((1.55, 284, "the whole molecule: 284 g/mol"), (0.35, UNIT, r"one unit $\mathrm{P_2O_5}$: ? g/mol")):
        c.path([(0.4, y), (0.4 + CM * m, y), (0.4 + CM * m, y + 0.8), (0.4, y + 0.8)], closed=True, width=0.9, fill=hue("P" if m == 284 else "Ca", 0.55))
        words(c, 0.4 + CM * m / 2, y + 0.4, t)
