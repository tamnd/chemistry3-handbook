"""S2, Chapter 2, fig:thw-block-melts. One block of ice on a plate at three looks."""

from _s2 import Art, page, strip
from _s2_02 import plate
from _s2_ice import block

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-block-melts", size=(FULL, 1.9), kind="drawing",
        alt=("Three pictures of one plate on a table. One: a block of ice with sharp corners. Two: the block is smaller and round, and it "
             "stands in a puddle. Three: only a puddle lies on the plate."))
def block_melts(c):
    page(c, FULL, 1.9)
    for b, m in zip(strip(c, 3, FULL, 1.9, top=3.0), (0.0, 0.55, 1.0), strict=True):
        x, y = (b[0] + b[2]) / 2, b[1] + 1.35
        plate(Art(c, (x, y)), 1.95)
        block(Art(c, (x - 0.1, y - 0.2), 0.86), m, wet=m == 0.55)
