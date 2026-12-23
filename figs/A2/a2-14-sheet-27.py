"""A2, Chapter 14, fig:cld-sheet-27. The sheet of file 27, from the measured list."""

from _a2 import page
from _a2_14 import FULL, single

from chb.figlib import figure

H = 3.3


@figure("a2-14-sheet-27", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A sheet with the carbon lines above and the proton lines below. File 27: 8 carbon lines at 200.5, 153.6, 148.9, 148.3, 128.1, 122.6, 26.0,  "
            "21.2 ppm; 5 proton signals at 8.57, 7.79, 7.48, 2.61, 2.40 ppm.")
def sheet(c):
    page(c, FULL, H)
    single(c, 27, H)
