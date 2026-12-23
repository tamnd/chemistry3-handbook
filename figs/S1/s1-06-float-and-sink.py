"""S1, Chapter 6, fig:flo-float-and-sink. An apple at the top of the water and a stone on the bottom."""

from _s1 import Art, page
from _s1_06 import floats, lie, tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-float-and-sink", size=(FULL, 2.7), kind="drawing",
        alt="Two clear tubs with water. In the first one an apple lies at the top of the water, and the word under it is floats. In the second one a stone lies on the bottom, and the word under it is sinks.")
def float_and_sink(c):
    page(c, FULL, 2.7)
    for x, word in ((3.35, "floats"), (10.1, "sinks")):
        with tub(c, x, 1.3, 2.7, 4.6, 0.72) as (top, low):
            if word == "floats":
                floats(c, "apple", x, top, 1.25)
            else:
                lie(c, "stone", (x, low + 0.05), 1.0)
        Art(c).word((x, 0.6), word)
