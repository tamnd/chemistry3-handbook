"""M1, Chapter 11, fig:tac-problem-spectrum. Problem: a drawn spectrum of an invented polypropylene with three areas of 119, 54 and 27 squares."""

import math

from _m1_11 import GREY, ONE, page, words
from chb.figlib import FULL, figure
from chb.figlib import spectra





@figure("m1-11-problem-read-a-spectrum", size=(FULL, 2.4), aspect="auto", kind="spectrum",
        alt="A spectrum with three groups of lines at 21.3, 20.5 and 19.8 ppm. Over the groups stand the numbers 119, 54 and 27.")
def problem_read_a_spectrum(c):
    page(c, FULL, 2.4)
    PARTS = ((21.5, 83.0), (21.2, 27.0), (21.0, 9.0), (20.7, 27.0), (20.5, 19.0), (20.2, 8.0), (19.95, 8.0), (19.85, 6.0), (19.7, 13.0))
    f = spectra.spectrum(c, 22.0, 19.5, 90, box=(1.0, 1.45, 12.5, 4.7), ticks=(22, 21, 20))
    c.path([f(22 - 2.5 * k / 700, sum(h * math.exp(-(((22 - 2.5 * k / 700) - at) / 0.035) ** 2) for at, h in PARTS)) for k in range(701)], color=ONE, width=1.4)
    for x, v in ((21.25, "119"), (20.47, "54"), (19.83, "27")):
        words(c, f(x, 0)[0], 5.35, v + " squares")
    words(c, 6.75, 0.4, "shift of the methyl carbon (ppm)")
    words(c, 13.2, 5.85, "invented", pos="left", colour=GREY)
