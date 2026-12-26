"""T1, Chapter 3, lab. The two slices, each on the scale with its own line."""

from _t1 import arrow, dotted_box, page, tint, words
from _t1_02 import METAL
from _t1_03 import box_lid, bread, scale

from chb.figlib import FULL, figure

H = 2.3


@figure("t1-03-lab-bread-on-the-balance", size=(FULL, H), kind="drawing",
        alt="Left: a slice of bread on a flat plate on a small scale. A dotted line goes round the slice, and an arrow marked water crosses it upwards. Right: the same kind of slice in a box with its lid on, on the scale. A dotted line goes round the box, and no arrow crosses it.")
def way(c):
    page(c, FULL, H)
    for x, name in ((1.7, "slice 1, in the open"), (8.4, "slice 2, lid on")):
        top = scale(c, x, 0.35, "0.1 g", w=3.4)
        if x < 5:
            c.path([(x + 0.3, top + 0.22), (x + 0.6, top), (x + 2.8, top), (x + 3.1, top + 0.22)], closed=True, width=1.0, fill=tint(METAL, 0.25))
            bread(c, x + 0.75, top + 0.3, w=1.9, h=1.1)
            dotted_box(c, x + 0.45, top + 0.12 + 0.13, x + 2.95, top + 1.8)
            arrow(c, [(x + 1.7, top + 1.5), (x + 1.7, top + 3.0)], "gone")
            words(c, x + 2.0, top + 2.6, "water", pos="right")
        else:
            box_lid(c, x + 0.45, top, 2.5, 1.55)
            bread(c, x + 0.75, top + 0.1, w=1.9, h=1.1)
            dotted_box(c, x + 0.05, top + 0.04, x + 3.35, top + 2.05)
            words(c, x + 1.7, top + 2.6, "no arrow crosses")
        words(c, x + 1.7, 5.4, name)
