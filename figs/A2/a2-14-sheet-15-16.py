"""A2, Chapter 14, fig:cld-sheet-15-16. The sheets of files 15 and 16: carbon and proton, from the measured lists."""

from _a2 import page
from _a2_14 import FULL, pair

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-15-16", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two sheets with the carbon lines on the left and the proton lines on the right. File 15: 6 carbon lines at 168.7, 163.6, 132.8, 122.2,  "
            "116.2, 52.3 ppm; 3 proton signals at 7.86, 6.82, 3.84 ppm. File 16: 6 carbon lines at 178.0, 164.1, 133.7, 131.6, 116.2, 58.2 ppm; 3 proton  "
            "signals at 7.86, 7.01, 3.86 ppm.")
def sheet(c):
    page(c, FULL, H)
    pair(c, 15, 16, H)
