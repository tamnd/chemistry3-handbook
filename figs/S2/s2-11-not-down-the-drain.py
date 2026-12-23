"""S2, Chapter 11, fig:jrn-not-down-the-drain. Old oil and a wet wipe go into the bin; paint, old medicine and a battery go to a place that collects them."""

from _s2 import Art, box, page
from _s2_11 import battery, bin_, crate, oil_box, paint, pills, way, wipe

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-not-down-the-drain", size=(FULL, 2.8), kind="drawing",
        alt="Two pictures. Left: a closed box with old, cold oil and a wet wipe, and arrows go from them to an open bin. Right: a pot of paint, a strip of "
            "old medicine and a battery, and arrows go from them down to a green crate of the place that collects such things.")
def not_down_the_drain(c):
    page(c, FULL, 2.8)
    h = 2.54 * 2.8 - 0.05
    for x0, x1, fill in ((0.05, 6.0, "#FFF6E3"), (6.25, 13.4, "#EAF3E2")):
        Art(c).shape(box(x0, 0.05, x1, h, 0.3), fill, "#C9B99C", 1.0)
    bin_(Art(c, (4.3, 0.6), 1.25))
    oil_box(Art(c, (1.45, 4.7), 1.2))
    wipe(Art(c, (1.45, 1.8), 1.15))
    way(c, [(2.6, 5.3), (3.7, 5.35), (4.4, 4.55)])
    way(c, [(2.4, 2.2), (2.75, 2.2)], head=0.16)
    crate(Art(c, (9.8, 0.5), 1.3))
    paint(Art(c, (7.7, 4.0), 1.1))
    pills(Art(c, (9.9, 4.4), 1.25))
    battery(Art(c, (12.1, 4.2), 1.15))
    for x in (7.7, 9.9, 12.1):
        way(c, [(x, 3.7), (x, 2.1)])
