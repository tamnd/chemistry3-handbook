"""S1, Chapter 6, fig:flo-bowl-floats-spoon-sinks. Two things of metal: the bowl floats, the spoon sinks."""

from _s1 import CM, page
from _s1_06 import floats, lie, tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-bowl-floats-spoon-sinks", size=(FULL, 2.6), kind="drawing",
        alt="A wide clear tub with water. A metal bowl lies at the top of the water. A metal spoon lies on the bottom.")
def bowl_floats_spoon_sinks(c):
    page(c, FULL, 2.6)
    x = CM * FULL / 2
    with tub(c, x, 0.3, 6.1, 5.6, 0.68) as (top, low):
        floats(c, "bowl", x - 2.3, top, 1.75)
        lie(c, "metal spoon", (x + 2.5, low + 0.06), 0.95)
