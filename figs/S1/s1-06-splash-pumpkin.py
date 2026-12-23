"""S1, Chapter 6, fig:flo-splash-pumpkin. The pumpkin is held, let go, and floats."""

from _s1 import CM, Art, page, strip, towel
from _s1_06 import floats, lie, reach, splash, tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-splash-pumpkin", size=(FULL, 2.75), kind="drawing",
        alt="Three numbered pictures of a clear tub on a table. One: two hands hold a huge pumpkin over the water. Two: the pumpkin comes into the water, and drops fly up. Three: the pumpkin lies at the top of the water, with more than half of it under the water.")
def splash_pumpkin(c):
    page(c, FULL, 2.75)
    for k, b in enumerate(strip(c, 3, FULL, 2.75, top=1.6)):
        x, y = (b[0] + b[2]) / 2, 0.85
        towel(Art(c, (x, y)), 1.9, h=0.16)
        with tub(c, x, y, 1.85, 2.6, 0.62) as (top, _):
            if k:
                floats(c, "pumpkin", x, top, 1.02, deep=(0, 0.42, None)[k])
        if k == 0:
            lie(c, "pumpkin", (x, 4.0), 0.9)
            for d in (-1, 1):
                reach(c, b, (x + 3.4 * d, 7.2), (x + 1.13 * d, 4.75), "grandfather")
        if k == 1:
            splash(c, x, top, 1.35)
