"""A2, Chapter 14, fig:cld-sheet-23. The sheet of file 23, from the measured list, with spots from the raw map."""

from _a2 import page
from _a2_14 import FULL, mapped

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-23", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A sheet with the carbon lines and an HMBC map above and the proton lines below. File 23: 8 carbon lines at 175.8, 159.7, 145.5, 130.5,  "
            "120.4, 116.5, 115.3, 20.8 ppm; 4 proton signals at 7.69, 6.79, 6.76, 2.31 ppm.")
def sheet(c):
    page(c, FULL, H)
    mapped(c, 23, H)
