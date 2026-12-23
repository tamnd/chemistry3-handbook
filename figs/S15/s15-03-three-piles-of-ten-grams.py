"""S15, Chapter 3, fig:tbl-three-piles-of-ten-grams. Ten grams of water, salt and sugar."""

from _s15 import page
from _s15_03 import heap, tumbler, weigh

from chb.figlib import FULL, figure


@figure("s15-03-three-piles-of-ten-grams", size=(FULL, 1.75), kind="drawing",
        alt="Three pocket scales side by side. Each shows 10.0 g. On the first is a small glass with water, on the second a heap of salt, on the third a heap of sugar.")
def f(c):
    page(c, FULL, 1.75)
    for x, name in ((2.3, "water"), (6.73, "salt"), (11.16, "sugar")):
        top = weigh(c, x, 0.65, "10.0 g", name, w=3.0)
        if name == "water":
            tumbler(c, x, top, 1.5, 1.9, 0.2)
        else:
            # the same scale as the glass: 10 g of salt are about 8 mL and 10 g of sugar about 12 mL, with air between the grains
            heap(c, x, top, *((2.0, 0.62) if name == "salt" else (2.3, 0.72)), k=0.9 if name == "salt" else 0.8)
    c.text((2.3 + 1.05, 2.85), "(without", pos="right")
    c.text((2.3 + 1.05, 2.43), "the glass)", pos="right")
