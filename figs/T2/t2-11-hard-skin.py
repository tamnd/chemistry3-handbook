"""T2, Chapter 11, fig:scd-hard-skin. Two slices, cut through: one that dried too fast with a cracked hard skin, and one that dried slowly
and evenly."""

from _t2 import GREY, MARK, STILL, WATER, page, tint, words
from _t2_01 import rect
from _t2_11 import SAND
from chb.figlib import figure


@figure("t2-11-hard-skin", size=((4.77), 2.6), kind="drawing",
        alt="On the left a slice with a thick dry skin, two cracks and a dark wet middle. On the right a smaller slice with one "
            "even pale colour.")
def views(c):
    page(c, (4.77), 2.6)
    rect(c, 0.6, 1.5, 5.6, 4.7, colour=STILL, fill=SAND, k=0.35, width=1.5)
    rect(c, 1.05, 1.95, 5.15, 4.25, colour=tint(STILL, 0.3), fill=WATER, k=0.45, width=0.9)
    for x, y, s in ((2.0, 4.7, -1), (4.2, 4.7, -1), (3.3, 1.5, 1)):
        c.polygon([(x - 0.12, y), (x + 0.02, y + 0.42 * s), (x - 0.03, y + 0.62 * s), (x + 0.13, y)], fill="#FFFFFF", color=STILL, width=1.0, layer=MARK)
    words(c, 3.1, 3.1, ["the middle is", "still wet"])
    words(c, 3.1, 5.4, "dried too fast")
    words(c, 3.1, 0.9, "a hard skin with cracks", colour=STILL)
    rect(c, 7.3, 1.9, 11.2, 4.3, colour=STILL, fill=SAND, k=0.7, width=1.2)
    words(c, 9.25, 3.1, ["dry right", "through"])
    words(c, 9.25, 5.4, "dried slowly")
    words(c, 9.25, 0.9, "it shrank evenly", colour=STILL)
    for x0, y0, w, h in ((7.0, 1.5, 4.5, 3.2),):
        c.path([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], closed=True, color=GREY, width=0.7, dash="dashed")
