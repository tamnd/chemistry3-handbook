"""E1, Chapter 7, fig:bak-foam-in-hot-water. A photograph of baking powder in hot water, by Lou Sander, 2014."""

from _e1_07 import page

from chb.figlib import WIDE, figure, photo
from chb.figlib.tikz import MARK

H = 3.45


@figure("e1-07-foam-in-hot-water", size=(WIDE, H), kind="photograph",
        alt="Photograph of a glass on a wooden table. White foam with large bubbles stands over its rim. Below the foam the water is white, and some foam has run down to "
            "the table.")
def foam_in_hot_water(c):
    page(c, WIDE, H)
    img = photo.read("photos/baking-powder-in-hot-water")
    q = photo.show(c, img, 5.0, at=(0.3, 8.55))
    for px, y, words in (((560, 190), 7.4, "large bubbles"), ((560, 520), 5.2, "white: full of"), ((560, 1090), 2.2, "clear water")):
        at, end = q.p(px), (6.35, y)
        c.segment(at, end, color="white", width=2.0, layer=MARK)
        c.segment(at, end, width=0.7, layer=MARK)
        c.point(at, r=1.5)
        c.text(end, words, pos="right", gap=2)
    c.text((6.35, 4.72), "small bubbles", pos="right", gap=2)
