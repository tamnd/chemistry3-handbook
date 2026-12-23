"""S1, Chapter 6, fig:flo-splash-spoon. The spoon is held, let go, and lies on the bottom."""

from _s1 import Art, page, spoon, strip, towel
from _s1_06 import lie, reach, splash, tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-splash-spoon", size=(FULL, 2.75), kind="drawing",
        alt="Three numbered pictures of a clear tub on a table. One: a hand holds a small metal spoon over the water. Two: the spoon goes down in the water, and drops fly up. Three: the spoon lies on the bottom of the tub.")
def splash_spoon(c):
    page(c, FULL, 2.75)
    for k, b in enumerate(strip(c, 3, FULL, 2.75, top=1.6)):
        x, y = (b[0] + b[2]) / 2, 0.85
        towel(Art(c, (x, y)), 1.9, h=0.16)
        with tub(c, x, y, 1.85, 2.6, 0.62) as (top, low):
            if k == 1:
                spoon(Art(c, (x + 0.45, 3.2), 0.42, turn=160), "metal")
            if k == 2:
                lie(c, "metal spoon", (x, low + 0.05), 0.42)
        if k == 0:
            spoon(Art(c, (x + 0.25, 5.5), 0.42, turn=165), "metal")
            reach(c, b, (x + 3.2, 6.3), (x + 0.33, 5.25), "sam")
        if k == 1:
            splash(c, x + 0.3, top, 0.3)
