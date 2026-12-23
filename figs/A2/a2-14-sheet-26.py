"""A2, Chapter 14, fig:cld-sheet-26. The sheet of file 26, from the measured list."""

from _a2 import page
from _a2_14 import FULL, single

from chb.figlib import figure

H = 3.3


@figure("a2-14-sheet-26", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A sheet with the carbon lines above and the proton lines below. File 26: 10 carbon lines at 134.5, 131.9, 130.0, 129.6, 129.3, 127.9, 127.0,  "
            "126.9, 126.3, 119.8 ppm; 4 proton signals at 8.02, 7.85 to 7.67, 7.56, 7.54 to 7.48 ppm.")
def sheet(c):
    page(c, FULL, H)
    single(c, 26, H)
