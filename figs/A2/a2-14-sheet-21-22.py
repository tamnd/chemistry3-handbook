"""A2, Chapter 14, fig:cld-sheet-21-22. The sheets of files 21 and 22: carbon and proton, from the measured lists."""

from _a2 import page
from _a2_14 import FULL, pair

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-21-22", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two sheets with the carbon lines on the left and the proton lines on the right. File 21: 7 carbon lines at 200.2, 153.7, 149.1, 136.9,  "
            "127.2, 121.8, 25.9 ppm; 5 proton signals at 8.67, 8.03, 7.81, 7.45, 2.71 ppm. File 22: 8 carbon lines at 200.0, 160.4, 125.5, 50.7, 45.2,  "
            "33.5, 28.3, 24.5 ppm; 5 proton signals at 5.88, 2.20, 2.17, 1.94, 1.04 ppm.")
def sheet(c):
    page(c, FULL, H)
    pair(c, 21, 22, H)
