"""A2, Chapter 14, fig:cld-sheet-11-12. The sheets of files 11 and 12: carbon and proton, from the measured lists."""

from _a2 import page
from _a2_14 import FULL, pair

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-11-12", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two sheets with the carbon lines on the left and the proton lines on the right. File 11: 6 carbon lines at 192.0, 145.6, 134.2, 129.9,  "
            "129.7, 21.9 ppm; 4 proton signals at 9.97, 7.78, 7.33, 2.44 ppm. File 12: 8 carbon lines at 192.7, 139.1, 136.6, 135.4, 130.2, 129.0, 127.4,  "
            "21.3 ppm; 4 proton signals at 9.99, 7.69 to 7.67, 7.45 to 7.40, 2.43 ppm.")
def sheet(c):
    page(c, FULL, H)
    pair(c, 11, 12, H)
