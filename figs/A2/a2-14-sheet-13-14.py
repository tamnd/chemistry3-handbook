"""A2, Chapter 14, fig:cld-sheet-13-14. The sheets of files 13 and 14: carbon and proton, from the measured lists."""

from _a2 import page
from _a2_14 import FULL, pair

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-13-14", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two sheets with the carbon lines on the left and the proton lines on the right. File 13: 8 carbon lines at 192.9, 140.7, 134.3, 133.7,  "
            "132.1, 131.9, 126.4, 19.7 ppm; 6 proton signals at 10.26, 7.79, 7.47, 7.35, 7.25, 2.66 ppm. File 14: 6 carbon lines at 196.0, 162.0, 130.7,  "
            "128.6, 115.2, 26.3 ppm; 3 proton signals at 7.83, 6.84, 2.47 ppm.")
def sheet(c):
    page(c, FULL, H)
    pair(c, 13, 14, H)
