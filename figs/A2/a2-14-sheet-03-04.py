"""A2, Chapter 14, fig:cld-sheet-03-04. The sheets of files 3 and 4: carbon and proton, from the measured lists."""

from _a2 import page
from _a2_14 import FULL, pair

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-03-04", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two sheets with the carbon lines on the left and the proton lines on the right. File 3: 4 carbon lines at 186.9, 42.4, 22.1, 16.0 ppm; 3  "
            "proton signals at 2.14, 1.55, 0.88 ppm. File 4: 5 carbon lines at 143.8, 140.9, 117.2, 114.0, 18.0 ppm; 5 proton signals at 6.45, 5.18,  "
            "5.05, 4.98, 1.83 ppm.")
def sheet(c):
    page(c, FULL, H)
    pair(c, 3, 4, H)
