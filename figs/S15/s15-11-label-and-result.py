"""S15, Chapter 11, fig:bur-label-and-result. Five percent and 0.84 mol/L are the same bottle."""

from _s15 import COUNTS, TWO, page
from _s15_11 import MARK, card, words

from chb.figlib import FULL, figure

GRAMS = 1005 * 0.05
MOLES = GRAMS / 60.05
assert f"{GRAMS:.1f} {MOLES:.2f}" == "50.2 0.84"


@figure("s15-11-label-and-result", size=(FULL, 2.0), kind="drawing",
        alt="Three places in a row. The label: 5 percent, that is 5 g of acid in 100 g of vinegar. In one litre: 1005 g of vinegar with 50.2 g of acid. The titration: 0.84 mol in each litre. The arrows between the last two say divided by 60.05 g/mol, and back times 60.05 g/mol.")
def f(c):
    page(c, FULL, 2.0)
    y = 2.35
    card(c, 1.85, y, 3.3, 1.5, ["the label: 5 \\%,", "5 g of acid in", "100 g of vinegar"], TWO)
    card(c, 6.4, y, 3.1, 1.5, ["one litre:", "1005 g, and 50.2 g", "of it is acid"])
    card(c, 11.75, y, 3.0, 1.5, ["the titration:", "0.84 mol of acid", "in each litre"], COUNTS)
    c.arrow((3.6, y), (4.75, y), color=MARK, width=1.6)
    c.arrow((8.05, y + 0.35), (10.15, y + 0.35), color=MARK, width=1.6)
    c.arrow((10.15, y - 0.35), (8.05, y - 0.35), color=MARK, width=1.6)
    words(c, 9.1, y + 1.65, ["divided by", "60.05 g/mol"], color=MARK)
    words(c, 9.1, y - 1.25, ["times", "60.05 g/mol"], color=MARK)
