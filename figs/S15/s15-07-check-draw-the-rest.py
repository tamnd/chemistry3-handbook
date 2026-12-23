"""S15, Chapter 7, fig:run-check-draw-the-rest. A box with four N2 and six H2, and an empty box."""

from _s15 import MARK, page
from _s15_06 import crowd

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("s15-07-check-draw-the-rest", size=(FULL, 1.95), kind="drawing",
        alt="Left, before: a box with four molecules of N2 and six molecules of H2. Right, after: an empty box.")
def f(c):
    page(c, FULL, 1.95)
    crowd(c, 0.3, 0.3, 5.9, 4.2, {"N2": 4, "H2": 6}, r=0.27, seed=6)
    ch.box(c, 7.6, 0.3, 13.2, 4.2)
    c.arrow((6.2, 2.25), (7.3, 2.25), color=MARK, width=1.6)
    c.text((3.1, 4.55), "before")
    c.text((10.4, 4.55), "after: your drawing")
