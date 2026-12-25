"""P7, Chapter 10, fig:duk-check-which-reason. Three couples for question 3, with invented numbers. The answer is in solutions.md."""

from _p7 import STRUT, page
from _p7_10 import grid

from chb.figlib import FULL, figure

ROWS = [["", "0.1 V/s", "1 V/s", "1 V/s, a tenth of it", "over the one at 0.1 V/s"],
        ["couple 1", "66 mV", "92 mV", "59 mV", "0.96"],
        ["couple 2", "66 mV", "92 mV", "92 mV", "0.92"],
        ["couple 3", "58 mV", "58 mV", "58 mV", "1.09"]]


@figure("p7-10-check-which-reason", size=(FULL, 2.1), kind="drawing",
        alt="A table with invented numbers. Distances at 0.1 volt in a second, at 1 volt in a second, and at 1 volt in a second with a tenth of the partner; then the peak over the root of the speed at 1 volt in a second divided by the "
            "one at 0.1. Couple 1: 66, 92 and 59 millivolts, 0.96. Couple 2: 66, 92 and 92 millivolts, 0.92. Couple 3: 58 millivolts three times, 1.09.")
def which(c):
    page(c, FULL, 2.1)
    c.text((5.95, 4.75), STRUT + "distance of the peaks at")
    c.text((11.05, 4.75), STRUT + "peak / root at 1 V/s")
    grid(c, 0.2, 4.35, (2.1, 1.9, 1.9, 3.5, 4.1 - 0.4), ROWS, h=0.8)
    c.text((0.32, 4.75), STRUT + "invented", pos="right", gap=0)
