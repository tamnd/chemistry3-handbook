"""E1, Chapter 2, fig:hai-opening. A finger runs along a hair with the scales and against them."""

from _e1 import page
from _e1_02 import STRUT, finger, ground

from chb.figlib import FULL, figure


@figure("e1-02-two-ways-along-a-hair", size=(FULL, 2.0), kind="drawing",
        alt="A hair in a side view, two times, with its root on the left. Its scales lie like tiles, and their free edges point to the right. On the left a "
            "finger moves to the right and slides over the edges. On the right a finger moves to the left and runs against an edge.")
def two_ways(c):
    page(c, FULL, 2.0)
    for x, way, word in ((0.2, 1, "to the end: smooth"), (6.95, -1, "to the root: rough")):
        ground(c, x, x + 6.3, 0.95, 1.7, step=0.9, lift=0.2, plate=0.16)
        tip = (x + 2.75, 1.86) if way > 0 else (x + 3.78, 1.8)
        finger(c, tip, 90 + 38 * way, length=2.5, r=0.5)
        a, b = (x + 3.7, x + 5.5) if way > 0 else (x + 2.7, x + 0.9)
        c.arrow((a, 2.5), (b, 2.5), color="ink", width=1.6)
        c.text(((x + 4.75) if way > 0 else (x + 1.6), 3.1), STRUT + word)
        c.text((x, 0.55), STRUT + "root", pos="right", gap=0, color="mutedtext")
        c.text((x + 6.3, 0.55), STRUT + "end", pos="left", gap=0, color="mutedtext")
