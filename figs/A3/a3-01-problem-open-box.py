"""A3, Chapter 1, fig:ins-problem-open-box. An instrument from above; its purpose and the boxes are asked for."""

from _a3 import page
from _a3_01_lab import cloud_meter
from chb.figlib import WIDE, figure

COLOURS = "real"


@figure("a3-01-problem-open-box", size=(WIDE, 2.25), kind="apparatus",
        alt="An open box from above. A lamp on the left sends a band of light through a round cup to a black end on the right. A diode stands beside the cup, at a "
            "right angle to the band. Two wires go from it to a converter, and from there one goes to a screen with a question mark.")
def box(c):
    page(c, WIDE, 2.25)
    cloud_meter(c)
