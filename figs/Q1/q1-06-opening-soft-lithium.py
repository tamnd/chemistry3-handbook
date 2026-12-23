"""Q1, Chapter 6, fig:spi-opening-soft-lithium. A photograph: lithium swims on paraffin oil. The record is photos/lithium-paraffin.yaml."""

from chb.figlib import figure
from chb.figlib import photo as ph

COLOURS = "real"


@figure("q1-06-opening-soft-lithium", size=(3.4, 2.3), kind="photograph",
        alt="A photograph of a glass with clear oil. A grey piece of lithium swims at the top of the oil.")
def lithium(c):
    p = ph.read("photos/lithium-paraffin")
    ph.show(c, p, width=8.4)
