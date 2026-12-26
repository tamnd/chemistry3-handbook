"""T1, Chapter 3, Section 2. The same stretch of a river in the morning and in the evening."""

from _t1 import BACK, FILL, GREY, WATER, page, tint, words

from chb.figlib import FULL, figure

H = 2.1


@figure("t1-03-steady-river", size=(FULL, H), kind="drawing",
        alt="Two pictures of the same piece of a river, cut open from the side, with a stone in the middle that is half under water. The level is the same in both. In the morning a dark piece of water stands beside the stone. In the evening the dark piece is gone, and only pale water is there. An arrow shows that the water runs to the right.")
def way(c):
    page(c, FULL, H)
    for x, name, dark in ((0.2, "in the morning", True), (6.95, "in the evening", False)):
        bed = [(x, 1.75), (x + 1.4, 1.55), (x + 2.6, 1.62), (x + 4.4, 1.4), (x + 6.3, 1.3)]
        c.path([*bed, (x + 6.3, 3.4), (x, 3.4)], closed=True, color=None, fill=tint(WATER, 0.78), layer=BACK)
        c.path([*bed, (x + 6.3, 0.75), (x, 0.75)], closed=True, color=None, fill=tint("#6B3F1D", 0.6), layer=BACK)
        c.path(bed, color="#6B3F1D", width=1.4)
        if dark:
            c.path([(x + 1.3, 1.57), (x + 2.35, 1.61), (x + 2.35, 3.4), (x + 1.3, 3.4)], closed=True, color=None, fill=tint(WATER, 0.25), layer=FILL)
        c.segment((x, 3.4), (x + 6.3, 3.4), color=WATER, width=1.5)
        c.path([(x + 2.75, 1.55), (x + 2.85, 2.8), (x + 3.25, 3.85), (x + 3.8, 3.95), (x + 4.15, 3.3), (x + 4.4, 1.42)], closed=True, width=1.2, fill=tint(GREY, 0.45))
        c.arrow((x + 4.75, 2.5), (x + 6.05, 2.5), color=WATER, width=2.0)
        words(c, x + 3.15, 0.35, name)
    words(c, 2.05, 4.55, "this water")
    c.segment((2.05, 4.3), (2.05, 3.5), width=0.7)
    words(c, 8.8, 4.55, "other water")
    c.segment((8.8, 4.3), (8.8, 3.5), width=0.7)
    words(c, 12.2, 3.75, "the same level", colour="mutedtext")
