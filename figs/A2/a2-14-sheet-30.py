"""A2, Chapter 14, fig:cld-sheet-30. The sheet of file 30, from the measured list."""

from _a2 import page
from _a2_14 import FULL, single

from chb.figlib import figure

H = 3.3


@figure("a2-14-sheet-30", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A sheet with the carbon lines above and the proton lines below. File 30: 7 carbon lines at 169.3, 154.9, 130.7, 129.4, 127.1, 35.1, 24.1  "
            "ppm; 4 proton signals at 7.94, 7.29, 2.96, 1.26 ppm.")
def sheet(c):
    page(c, FULL, H)
    single(c, 30, H)
