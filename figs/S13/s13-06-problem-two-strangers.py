"""S13, Chapter 6, fig:tea-problem-two-strangers. Seven prices of phosphorus, and five of boron with a printing mistake."""

from _s13 import page
from _s13_06 import PRICES, bars, eV

from chb.figlib import FULL, figure

A = PRICES["P"][:7]
B = list(PRICES["B"])
assert eV(B[3]) == "259"
B[3] = 25.9                      # the mistake of the problem: the decimal point has moved


@figure("s13-06-problem-two-strangers", size=(FULL, 2.7), kind="graph",
        alt="Two graphs. Atom A has the prices 10.5, 19.8, 30.2, 51.4, 65.0, 220 and 264 electronvolts. Atom B has the prices 8.30, 25.2, "
            "37.9, 25.9 and 340 electronvolts. The bars have the heights of these numbers.")
def two(c):
    page(c, FULL, 2.7)
    for x0, x1, words, p, top in ((0.3, 6.9, "atom A, the first seven prices", A, 280), (7.9, 13.0, "atom B, all five prices", B, 360)):
        bars(c, (x0, 1.0, x1, 5.6), p, top, numbers=[eV(v) for v in p])
        c.text(((x0 + x1) / 2, 0.45), words)
        c.text((x0, 6.4), "Price (eV)", pos="right", gap=0)
