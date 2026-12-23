"""A2, Chapter 14, fig:cld-sheet-01-02. The sheets of files 1 and 2: carbon and proton, from the measured lists."""

from _a2 import page
from _a2_14 import FULL, pair

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-01-02", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two sheets with the carbon lines on the left and the proton lines on the right. File 1: 3 carbon lines at 84.3, 76.5, 52.1 ppm; 1 proton  "
            "signals at 4.22 ppm. File 2: 3 carbon lines at 190.6, 39.7, 22.1 ppm; 2 proton signals at 2.37, 1.05 ppm.")
def sheet(c):
    page(c, FULL, H)
    pair(c, 1, 2, H)
