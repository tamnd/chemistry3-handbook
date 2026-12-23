"""S1, Chapter 3, fig:fee-problem-four-in-a-row. Four things to put in a row from soft to hard."""

from _s1 import card, page, thing
from _s1_03 import bread

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-03-problem-four-in-a-row", size=(FULL, 1.35), kind="drawing",
        alt="Four cards with a boot of rubber, a pan of metal, a pillow of cloth and a loaf of bread.")
def four_in_a_row(c):
    page(c, FULL, 1.35)
    for k, (n, m) in enumerate((("boot", "rubber"), ("pan", "metal"), ("pillow", "cloth"), ("bread", ""))):
        x = 0.05 + 3.38 * k
        a = card(c, x, 0.05, x + 3.22, 3.35)
        if n == "bread":
            bread(a.sub((0, 0.45)))
        else:
            at, s = {"boot": ((-0.2, 0), 1), "pan": ((-0.4, 0.5), 0.74), "pillow": ((0, 0.45), 1)}[n]
            thing(a.sub(at, s), n, m)
