from _p8 import body, page
from _p8_drop import tear

from chb.figlib import WIDE, figure

COLOURS = "real"


@figure("p8-01-check-rain-tear", size=(WIDE, 2.0), kind="drawing",
        alt="A drop as weather maps draw it: round below, with a long tail that ends in a sharp point above.")
def rain_tear(c):
    page(c, WIDE, 2.0)
    body(c, tear(5.4, 1.75, 1.25, 2.95), width=1.6)
