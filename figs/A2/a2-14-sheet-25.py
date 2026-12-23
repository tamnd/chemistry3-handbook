"""A2, Chapter 14, fig:cld-sheet-25. The sheet of file 25, from the measured list, with spots from the raw map."""

from _a2 import page
from _a2_14 import FULL, mapped

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-25", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A sheet with the carbon lines and an HMBC map above and the proton lines below. File 25: 10 carbon lines at 168.1, 134.2, 131.6, 130.4,  "
            "129.6, 66.2, 29.5, 29.4, 23.4, 14.4 ppm; 8 proton signals at 8.01, 7.59, 7.47, 4.91, 4.30, 1.77, 1.44 to 1.40, 0.95 ppm.")
def sheet(c):
    page(c, FULL, H)
    mapped(c, 25, H)
