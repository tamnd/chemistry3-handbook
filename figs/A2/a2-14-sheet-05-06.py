"""A2, Chapter 14, fig:cld-sheet-05-06. The sheets of files 5 and 6: carbon and proton, from the measured lists."""

from _a2 import page
from _a2_14 import FULL, pair

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-05-06", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two sheets with the carbon lines on the left and the proton lines on the right. File 5: 4 carbon lines at 171.0, 52.0, 37.5, 25.8 ppm; 3  "
            "proton signals at 3.72, 3.57, 2.92 ppm. File 6: 5 carbon lines at 142.9, 131.5, 130.6, 130.2, 66.7 ppm; 2 proton signals at 7.45 to 7.36,  "
            "4.63 ppm.")
def sheet(c):
    page(c, FULL, H)
    pair(c, 5, 6, H)
