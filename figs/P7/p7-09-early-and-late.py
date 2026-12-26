"""P7, Chapter 9, fig:way-early-and-late. What hides a root of the time, and what it does to the current."""

from _p7 import page
from _p7_09 import grid

from chb.figlib import FULL, figure


@figure("p7-09-early-and-late", size=(FULL, 3.2), kind="drawing",
        alt="A table with seven rows. At the start: the crossing is slow, less current; volts are lost in the liquid, less current; the cloud is charged, more current; the meter is too slow, the peak is blurred. At "
            "the end: the back side is reached, the current falls faster; the water moves, the current stops falling; another step is slow, a rest of current stays.")
def table(c):
    page(c, FULL, 3.2)
    grid(c, 0.25, 7.75, (2.3, 5.9, 4.75), [
        ["when", "cause", "what the current does"],
        ["at the start", "the crossing is slow", "it is too small"],
        ["", "volts are lost in the liquid", "it is too small"],
        ["", "the cloud of charge fills", "it is too large"],
        ["", "the meter is slow", "the peak is blurred"],
        ["at the end", "the back side is reached", "it falls faster"],
        ["", "the water moves", "it stops falling"],
        ["", "another step is slow", "a rest stays"],
    ], h=0.92, left=3)
    c.segment((0.25, 7.75 - 5 * 0.92), (13.2, 7.75 - 5 * 0.92), color="ink", width=0.9)
