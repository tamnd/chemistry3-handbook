"""S15, Chapter 6, fig:lou-problem-boxes. A box with nitrogen and oxygen before a reaction, and the box after it."""

from _s15 import MARK, page
from _s15_06 import crowd, eq

from chb.figlib import FULL, figure

eq("2 N2 + 4 O2 -> 4 NO2")


@figure("s15-06-problem-boxes", size=(FULL, 1.55), kind="drawing",
        alt="Left, before: a box with two molecules of N2 and four molecules of O2. Right, after: a box with four molecules of NO2.")
def f(c):
    page(c, FULL, 1.55)
    crowd(c, 0.3, 0.3, 5.9, 3.2, {"N2": 2, "O2": 4}, r=0.27, seed=8)
    crowd(c, 7.6, 0.3, 13.2, 3.2, {"NO2": 4}, r=0.27, seed=3)
    c.arrow((6.2, 1.75), (7.3, 1.75), color=MARK, width=1.6)
    c.text((3.1, 3.55), "before")
    c.text((10.4, 3.55), "after")
