"""A3, Chapter 1, fig:ins-answer-open-box. The instrument of fig:ins-problem-open-box with the names of its boxes."""

from _a3 import page
from _a3_01_lab import cloud_meter
from chb.figlib import WIDE, figure

COLOURS = "real"


@figure("a3-01-answer-open-box", size=(WIDE, 2.25), kind="apparatus",
        alt="The same open box with names: the lamp is the source, the cup the sample, the diode the detector, and the screen gives the number. An arrow from the cup "
            "to the diode has the words: selector, only light that turns aside.")
def box(c):
    page(c, WIDE, 2.25)
    cloud_meter(c, names=True)
