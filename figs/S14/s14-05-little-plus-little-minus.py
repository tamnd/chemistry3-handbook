"""S14, Chapter 5, fig:une-little-plus-little-minus. Five polar bonds with the signs of their ends, from the table."""

from _s14_05 import bond, page
from chb.figlib import FULL, figure

FIVE = [("H", "Cl"), ("C", "H"), ("O", "H"), ("C", "O"), ("C", "F")]


@figure("s14-05-little-plus-little-minus", size=(FULL, 0.95), kind="drawing",
        alt="Five bonds as two balls each, with signs above the balls. H plus and Cl minus. C minus and H plus. O minus and H plus. C plus and O minus. "
            "C plus and F minus.")
def five(c):
    page(c, FULL, 0.95)
    for k, (a, b) in enumerate(FIVE):
        bond(c, 1.45 + 2.64 * k, 0.75, a, b, far=1.35, r=0.38, up=0.75)
