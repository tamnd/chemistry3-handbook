"""A2, Chapter 14, fig:cld-sheet-19-20. The sheets of files 19 and 20: carbon and proton, from the measured lists."""

from _a2 import page
from _a2_14 import FULL, pair

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-19-20", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two sheets with the carbon lines on the left and the proton lines on the right. File 19: 6 carbon lines at 192.9, 166.6, 138.9, 135.7,  "
            "129.9, 129.5 ppm; 4 proton signals at 13.40, 10.10, 8.13 to 8.11, 8.02 to 7.99 ppm. File 20: 6 carbon lines at 177.3, 160.2, 153.2, 124.6,  "
            "110.2, 13.8 ppm; 4 proton signals at 9.53, 7.34, 6.39, 2.41 ppm.")
def sheet(c):
    page(c, FULL, H)
    pair(c, 19, 20, H)
