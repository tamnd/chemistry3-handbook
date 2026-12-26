"""S15, Chapter 9, fig:mlr-dilute-by-five. Twenty dots in 20 mL and in 100 mL."""

from _s15 import MARK, page
from _s15_09 import tank_dots, words

from chb.figlib import FULL, figure


@figure("s15-09-dilute-by-five", size=(FULL, 2.4), kind="particles",
        alt="Two glasses of the same size with 20 dots each. In the left one the liquid is low, 20 mL with 0.50 mol/L, and the dots are crowded. "
            "In the right one it is five times as high, 100 mL with 0.10 mol/L, and the dots are far apart.")
def f(c):
    page(c, FULL, 2.4)
    k = 0.038
    tank_dots(c, 2.9, 1.5, 4.0, 4.3, 20 * k, 20, 3)
    tank_dots(c, 10.4, 1.5, 4.0, 4.3, 100 * k, 20, 4)
    c.arrow((5.4, 3.4), (7.9, 3.4), color=MARK, width=1.3)
    words(c, 6.65, 4.2, ["fill up", "with water"], color=MARK)
    words(c, 2.9, 1.0, ["20 mL, 0.50 mol/L", "20 dots"])
    words(c, 10.4, 1.0, ["100 mL, 0.10 mol/L", "20 dots"])
