"""A2, Chapter 14, fig:cld-sheet-24. The sheet of file 24, from the measured list."""

from _a2 import page
from _a2_14 import FULL, single

from chb.figlib import figure

H = 3.3


@figure("a2-14-sheet-24", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A sheet with the carbon lines above and the proton lines below. File 24: 7 carbon lines at 173.9, 155.5, 130.9, 129.1, 115.1, 35.8, 29.6  "
            "ppm; 7 proton signals at 12.08, 9.17, 7.00, 6.66, 3.38, 2.69, 2.45 ppm.")
def sheet(c):
    page(c, FULL, H)
    single(c, 24, H)
