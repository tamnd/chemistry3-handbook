"""A2, Chapter 14, fig:cld-sheet-07-08. The sheets of files 7 and 8: carbon and proton, from the measured lists."""

from _a2 import page
from _a2_14 import FULL, pair

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-07-08", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two sheets with the carbon lines on the left and the proton lines on the right. File 7: 5 carbon lines at 155.7, 133.02, 132.97, 118.0, 22.2  "
            "ppm; 3 proton signals at 7.13, 6.82, 2.25 ppm. File 8: 7 carbon lines at 156.3, 134.0, 130.0, 127.7, 123.5, 117.9, 17.9 ppm; 5 proton  "
            "signals at 7.21, 7.15, 6.91, 6.89, 2.20 ppm.")
def sheet(c):
    page(c, FULL, H)
    pair(c, 7, 8, H)
