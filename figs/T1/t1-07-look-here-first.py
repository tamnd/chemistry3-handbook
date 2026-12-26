"""T1, Chapter 7, Section 1. One feed, two layers, two streams that leave: the shares differ in all three."""

from _t1 import MASS, arrow, page, words
from _t1_07 import BUT, PROP, rect, tank, tint

from chb.figlib import FULL, figure

H = 2.8


def share(c, x, y, z, w=2.6, h=0.42):
    """A bar with the share z of propane."""
    rect(c, x, y, x + w * z, y + h, colour=PROP, fill=tint(PROP, 0.45), width=0.9)
    rect(c, x + w * z, y, x + w, y + h, colour=BUT, fill=tint(BUT, 0.6), width=0.9)


@figure("t1-07-look-here-first", size=(FULL, H), kind="drawing",
        alt="A tall tank with a layer of liquid at the bottom and vapour above it. A feed comes in from the left. A stream of vapour leaves at the top and a stream of liquid at the bottom, both to the right. Beside each stream stands a bar with two colours for the light and the heavy substance. In the feed both parts are equal, in the vapour the light one has two thirds, and in the liquid the heavy one has two thirds.")
def way(c):
    page(c, FULL, H)
    tank(c, 5.5, 1.0, 7.7, 6.0, 0.36, r=0.5)
    words(c, 6.6, 4.4, "vapour")
    words(c, 6.6, 1.9, "liquid")
    arrow(c, [(1.2, 3.55), (5.4, 3.55)], colour=MASS, width=1.6)
    arrow(c, [(6.6, 6.0), (6.6, 6.55), (9.6, 6.55)], colour=MASS, width=1.6)
    arrow(c, [(6.6, 1.0), (6.6, 0.45), (9.6, 0.45)], colour=MASS, width=1.6)
    for x, y, z, text, dy in ((1.7, 3.95, 1 / 2, "feed", 0.75), (10.1, 6.3, 0.67, "vapour, richer in the light one", -0.4), (10.1, 0.25, 0.34, "liquid, richer in the heavy one", 0.8)):
        share(c, x, y, z)
        words(c, x + (1.3 if x < 5 else 0.9), y + dy, text)
    words(c, 10.1, 3.75, "light (propane)", pos="right", colour=PROP)
    words(c, 10.1, 3.25, "heavy (butane)", pos="right", colour=BUT)
