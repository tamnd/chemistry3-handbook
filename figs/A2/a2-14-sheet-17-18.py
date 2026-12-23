"""A2, Chapter 14, fig:cld-sheet-17-18. The sheets of files 17 and 18: carbon and proton, from the measured lists."""

from _a2 import page
from _a2_14 import FULL, pair

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-17-18", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two sheets with the carbon lines on the left and the proton lines on the right. File 17: 7 carbon lines at 196.5, 162.2, 136.7, 133.7,  "
            "121.0, 119.5, 117.7 ppm; 6 proton signals at 11.47, 9.15, 6.92, 6.79, 6.70, 6.45 ppm. File 18: 9 carbon lines at 203.1, 43.9, 31.8, 29.3,  "
            "29.2, 29.1, 22.7, 22.1, 14.1 ppm; 5 proton signals at 9.77, 2.42, 1.63, 1.30 to 1.26, 0.88 ppm.")
def sheet(c):
    page(c, FULL, H)
    pair(c, 17, 18, H)
