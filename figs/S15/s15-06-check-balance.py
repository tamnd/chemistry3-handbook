"""S15, Chapter 6, fig:lou-check-balance. Six molecules of CO and three of O2 in the left box, and an empty right box."""

from _s15 import MARK, page
from _s15_06 import crowd, eq

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

eq("6 CO + 3 O2 -> 6 CO2")


@figure("s15-06-check-balance", size=(FULL, 1.6), kind="drawing",
        alt="Left a box before the reaction with six molecules of CO and three molecules of O2. An arrow. Right an empty box with a question mark.")
def f(c):
    page(c, FULL, 1.6)
    crowd(c, 0.3, 0.3, 5.9, 3.3, {"CO": 6, "O2": 3}, r=0.25, seed=5)
    ch.box(c, 7.6, 0.3, 13.2, 3.3)
    c.text((10.4, 1.8), "?", size="LARGE", color=MARK)
    c.arrow((6.2, 1.8), (7.3, 1.8), color=MARK, width=1.6)
    c.text((3.1, 3.65), "before")
    c.text((10.4, 3.65), "after")
