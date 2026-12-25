"""A3, Chapter 9, fig:clm-grains. The same tube with large and with small grains, and the pressure."""

from _a3_09 import DISTURB, STREAM, grains, page, tint, tube, words
from chb.figlib import FULL, figure

H = 2.8


@figure("a3-09-grains-large-and-small", size=(FULL, H), kind="drawing",
        alt="Two equal pieces of tube. The upper one is filled with large grains and has a short bar for the pressure, one. The lower one is filled "
            "with grains of half the size and has a bar four times as long, four.")
def draw(c):
    page(c, FULL, H)
    for y, r, p, name in ((5.0, 0.3, 1, "large grains"), (2.0, 0.15, 4, "grains of half the size")):
        tube(c, 0.6, 7.0, y, 1.5, fill=tint(STREAM, 0.88))
        grains(c, 0.78, 6.82, y - 0.73, y + 0.73, r)
        words(c, 0.7, y + 1.15, name, pos="right")
        c.polygon([(8.4, y - 0.3), (8.4 + 1.1 * p, y - 0.3), (8.4 + 1.1 * p, y + 0.3), (8.4, y + 0.3)], fill=tint(DISTURB, 0.55), color=DISTURB, width=1.0)
        words(c, 8.55 + 1.1 * p, y, f"{p}", DISTURB, "right")
        c.arrow((7.35, y), (8.1, y), color="ink", width=1.0)
    words(c, 8.4, 6.15, "pressure for the same flow", pos="right")
