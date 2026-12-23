"""A2, Chapter 14, fig:cld-sheet-09-10. The sheets of files 9 and 10: carbon and proton, from the measured lists."""

from _a2 import page
from _a2_14 import FULL, pair

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-09-10", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two sheets with the carbon lines on the left and the proton lines on the right. File 9: 5 carbon lines at 191.0, 141.1, 134.9, 131.0, 129.6  "
            "ppm; 3 proton signals at 10.01, 7.95 to 7.91, 7.70 to 7.67 ppm. File 10: 5 carbon lines at 198.4, 171.5, 129.4, 29.5, 21.3 ppm; 4 proton  "
            "signals at 9.80, 5.94, 2.20, 2.03 ppm.")
def sheet(c):
    page(c, FULL, H)
    pair(c, 9, 10, H)
