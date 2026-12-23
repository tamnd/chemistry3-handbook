"""A2, Chapter 14, fig:cld-sheet-28. The sheet of file 28, from the measured list, with spots from the raw map."""

from _a2 import page
from _a2_14 import FULL, mapped

from chb.figlib import figure

H = 3.5


@figure("a2-14-sheet-28", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A sheet with the carbon lines and an HMBC map above and the proton lines below. File 28: 10 carbon lines at 194.2, 150.8, 148.4, 141.3,  "
            "109.6, 40.7, 31.8, 26.4, 21.6, 20.7 ppm; 10 proton signals at 9.44, 6.84, 4.79, 4.74, 2.51 to 2.42, 2.30 to 2.20, 2.16 to 2.09, 1.94 to  "
            "1.90, 1.77, 1.50 to 1.43 ppm.")
def sheet(c):
    page(c, FULL, H)
    mapped(c, 28, H)
