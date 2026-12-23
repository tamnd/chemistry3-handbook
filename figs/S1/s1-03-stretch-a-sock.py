"""S1, Chapter 3, fig:fee-stretch-a-sock. A sock is short, long, and short again."""

from _s1 import Art, page, strip
from _s1_03 import grip, sock

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-03-stretch-a-sock", size=(FULL, 1.75), kind="story",
        alt="Three pictures of two hands with a violet sock. One: the sock is short. Two: the hands pull it at its two ends, and the sock is long and thin. Three: the hands have come together, "
            "and the sock is as short as before.")
def stretch(c):
    page(c, FULL, 1.75)
    for (x0, _, x1, _), pull in zip(strip(c, 3, FULL, 1.75), (1.0, 1.5, 1.0), strict=True):
        a = Art(c, ((x0 + x1) / 2, 2.3), 0.84)
        w = 2.1 * pull
        sock(a.sub((-w / 2 - 0.02, 0)), pull)
        for s in (-1, 1):
            grip(a.sub((s * (w / 2 + 0.02), -0.05), 0.82), side=s)
