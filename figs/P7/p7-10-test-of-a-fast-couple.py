"""P7, Chapter 10, fig:duk-test-of-a-fast-couple. Three tests with a ruler."""

from _p7 import page
from _p7_10 import grid

from chb.figlib import FULL, figure

ROWS = [["what you compute", "a fast couple", "if not, perhaps"],
        ["peak / root of speed", "same at each speed", "a film, or filling"],
        ["distance of the peaks", "57 mV, one electron", "a resistance, a slow electron"],
        ["second peak, from the tail", "as high as the first", "the product is used up"]]


@figure("p7-10-test-of-a-fast-couple", size=(FULL, 1.7), kind="drawing",
        alt="A table with three tests. The peak divided by the root of the speed is the same at each speed for a fast couple; if not, perhaps a film or a filling current. The distance of the peaks is 57 millivolts for one electron; "
            "if not, perhaps a resistance or a slow electron. The second peak, from the tail, is as high as the first; if not, the product is used up.")
def tests(c):
    page(c, FULL, 1.7)
    grid(c, 0.2, 3.9, (4.4, 3.9, 4.75), ROWS, h=0.85, left=3)
