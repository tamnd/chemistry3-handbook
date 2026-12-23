"""S15, Chapter 3, fig:tbl-check-tile. Three tiles for the check question."""

from _s15 import page
from _s15_03 import tile

from chb.figlib import figure

W = 4.77


@figure("s15-03-check-tile", size=(W, 1.05), kind="drawing",
        alt="Three tiles of the wall table: aluminium with 26.98, copper with 63.55, gold with 197.0.")
def f(c):
    page(c, W, 1.05)
    for x, s in ((2.0, "Al"), (5.2, "Cu"), (8.4, "Au")):
        tile(c, x, 0.2, s, w=1.8, h=2.2)
