"""A2, Chapter 14, fig:cld-sheet-29. The sheet of file 29, from the measured list, with spots from the raw map."""

from _a2 import page
from _a2_14 import FULL, mapped

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-29", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A sheet with the carbon lines and an HMBC map above and the proton lines below. File 29: 12 carbon lines at 198.9, 143.2, 136.2, 135.9,  "
            "131.6, 39.7, 34.0, 33.5, 28.8, 27.2, 21.8, 18.9 ppm; 8 proton signals at 7.27, 6.11, 2.30, 2.07, 1.76, 1.62, 1.49, 1.07 ppm.")
def sheet(c):
    page(c, FULL, H)
    mapped(c, 29, H)
