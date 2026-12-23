"""S2, Chapter 10, fig:wtr-bread-gets-hard. A balance with a fresh slice of bread and a dry slice."""

from _s2 import TABLE, Art, ground, page
from _s2_10 import balance, bread

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-bread-gets-hard", size=(FULL, 2.8), kind="drawing",
        alt="A balance on a table. On the left pan stands a fresh, light slice of bread, and this pan is low. On the right pan stands a hard, dry slice "
            "with cracks, and this pan is high.")
def bread_gets_hard(c):
    page(c, FULL, 2.8)
    ground(c, 0.05, 0.05, 13.4, 2.54 * 2.8 - 0.05, floor=1.7, under=TABLE)
    one, two = balance(Art(c, (6.73, 0.7), 1.38), 0.32)
    bread(one.sub((0, -0.12), 1.0))
    bread(two.sub((0, -0.12), 1.0), dry=True)
