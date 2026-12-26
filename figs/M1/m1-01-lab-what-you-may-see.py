"""M1, Chapter 1, fig:btl-lab-table. The empty table for the lab, with the three classes under it."""

from _m1_01 import ONE, THREE, TWO, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

COLUMNS = ((0.3, 4.3, "the thing"), (4.3, 6.6, "its number"), (6.6, 9.9, "in tap water"), (9.9, 13.2, "in salt water"))


@figure("m1-01-lab-what-you-may-see", size=(FULL, 2.4), kind="map",
        alt="A table with the columns thing, number, in tap water and in salt water, and five empty rows. Under it three boxes: up in both, 2, 4 and 5; up only in salt water, 6; down in both, 1 and 3.")
def table(c):
    page(c, FULL, 2.4)
    top, row = 5.95, 0.6
    for a, b, t in COLUMNS:
        c.polygon([(a, top - row), (b, top - row), (b, top), (a, top)], fill=tint("#6B7280", 0.85), color="muted", width=0.7, layer=FILL)
        words(c, (a + b) / 2, top - row / 2, t)
        for k in range(1, 6):
            c.polygon([(a, top - row * (k + 1)), (b, top - row * (k + 1)), (b, top - row * k), (a, top - row * k)], color="muted", width=0.7)
    for a, b, t, n, colour in ((0.3, 4.5, "up in both", "2, 4, 5", ONE), (4.65, 8.85, "up only in salt water", "6", TWO), (9.0, 13.2, "down in both", "1, 3", THREE)):
        c.rounded_rect(a, 0.45, b, 2.0, 0.1, fill=tint(colour, 0.88), color=colour, width=1.0, layer=FILL)
        words(c, (a + b) / 2, 1.55, t, colour)
        words(c, (a + b) / 2, 0.9, "we expect " + n)
