"""E1, Chapter 9, fig:scl-first-bottle. A product stays in its first bottle."""

from _e1 import WATER, page
from _e1_09 import BAD, GOOD, IRON, quad
from _e1_09b import bottle

from chb.figlib import FILL, FULL, MARK, figure, tint


@figure("e1-09-first-bottle", size=(FULL, 2.2), kind="drawing",
        alt="Left a closed bottle with its label in a cupboard with a lock, high on the wall. Right a drink bottle and a cup, each with a clear liquid, and a red cross "
            "over both.")
def first(c):
    page(c, FULL, 2.2)
    c.text((3.2, 5.3), "its first bottle, its label, a lock")
    quad(c, 0.6, 0.7, 5.8, 4.7, color=IRON, width=2.2)
    c.segment((0.6, 1.0), (5.8, 1.0), color=IRON, width=1.4)
    bottle(c, 1.2, 1.05, 1.5, 3.0, BAD, "label", lock=True)
    c.rounded_rect(4.3, 2.2, 5.2, 2.95, 0.08, color=GOOD, width=1.4, fill=tint(GOOD, 0.6), layer=FILL)
    c.path([(4.48, 2.95), (4.48, 3.3), (4.6, 3.5), (4.9, 3.5), (5.02, 3.3), (5.02, 2.95)], color=GOOD, width=2.2)
    c.text((10.2, 5.3), "never a cup or a drink bottle")
    c.path([(8.4, 0.7), (9.6, 0.7), (9.6, 3.2), (9.2, 3.8), (9.2, 4.3), (8.8, 4.3), (8.8, 3.8), (8.4, 3.2)], closed=True, color=IRON, width=1.4, fill="white", layer=FILL)
    quad(c, 8.45, 0.75, 9.55, 2.8, color=None, fill=tint(WATER, 0.7), layer=FILL)
    quad(c, 8.72, 4.3, 9.28, 4.6, color=IRON, width=1.2, fill=tint(IRON, 0.5), layer=FILL)
    c.path([(10.6, 2.6), (10.85, 0.7), (12.15, 0.7), (12.4, 2.6)], color=IRON, width=1.6, layer=FILL)
    c.path([(10.7, 1.9), (10.88, 0.76), (12.12, 0.76), (12.3, 1.9)], closed=True, color=None, fill=tint(WATER, 0.7), layer=FILL)
    for a, b in (((8.0, 0.6), (12.7, 4.7)), ((8.0, 4.7), (12.7, 0.6))):
        c.segment(a, b, color=BAD, width=3.2, layer=MARK)
