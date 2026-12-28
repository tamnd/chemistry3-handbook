"""T6, Chapter 4, section 5. Four places for the cold. Pictures without a scale and without a design."""

# names
from _t6 import FILL, GREY, LINE, MADE, MAIN, MARK, REMOVED, TUBE, page, panel, rect, tint, words
from _t6_04 import cool

from chb.figlib import FULL, figure
# end

H = 3.55


def bed(c, x, y, w=1.3, h=1.0):
    """A bed of grains, cut open."""
    rect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, colour=TUBE, width=1.8, fill=tint(TUBE, 0.88), layer=FILL)
    for i in range(round((w - 0.1) / 0.2)):
        for j in range(4):
            c.circle((x - w / 2 + 0.14 + 0.2 * i + (0.05 if j % 2 else 0), y - h / 2 + 0.14 + 0.24 * j), 0.075, fill=tint(GREY, 0.55), color=GREY, width=0.5, layer=MAIN)


def cooler(c, x, y, r=0.32):
    """The sign of an exchanger with a wavy arrow of heat that leaves."""
    c.circle((x, y), r, fill="#ffffff", color=REMOVED, width=1.6, layer=MAIN)
    cool(c, (x, y + 0.02), (x, y - 1.0), width=1.6, layer=MARK)


@figure("t6-04-four-ways-to-cool", size=(FULL, H), kind="apparatus",
        alt="Four drawings. One: two beds with a cooler between them. Two: a tube full of grains whose wall is cooled over the whole length. Three: two beds, and cold feed is mixed into the hot gas between them. Four: the hot gas from the outlet runs along the feed and warms it, and gives its own heat away.")
def way(c):
    page(c, FULL, H)
    boxes = ((0.1, 4.6, 6.65, 8.9, "1. a cooler between beds"), (6.8, 4.6, 13.35, 8.9, "2. a cooled wall"), (0.1, 0.1, 6.65, 4.4, "3. cold feed between beds"), (6.8, 0.1, 13.35, 4.4, "4. the feed takes the heat"))
    for x0, y0, x1, y1, t in boxes:
        panel(c, x0, y0, x1, y1, t)
    flow = lambda p, q, col=LINE: c.arrow(p, q, color=col, width=1.8)
    y = 6.9                                                         # 1
    bed(c, 1.75, y)
    bed(c, 5.0, y)
    cooler(c, 3.38, y)
    flow((0.3, y), (1.05, y))
    flow((2.42, y), (3.02, y), MADE)
    flow((3.72, y), (4.3, y))
    flow((5.67, y), (6.4, y))
    words(c, 3.38, 5.2, "heat out", colour=REMOVED)
    y = 7.1                                                         # 2
    bed(c, 10.25, y, w=3.8)
    flow((7.1, y), (8.25, y))
    flow((12.25, y), (13.15, y))
    for x in (8.8, 9.75, 10.7, 11.65):
        cool(c, (x, y - 0.55), (x, y - 1.4), width=1.6)
    words(c, 10.25, 5.2, "heat out all the way", colour=REMOVED)
    y = 2.75                                                        # 3
    bed(c, 1.75, y)
    bed(c, 5.0, y)
    flow((0.3, y), (1.05, y))
    flow((2.42, y), (3.3, y), MADE)
    flow((3.4, y), (4.3, y))
    c.path([(0.65, y), (0.65, 1.3), (3.38, 1.3), (3.38, y - 0.08)], color=REMOVED, width=1.8, arrow="->")
    c.circle((0.65, y), 0.06, fill=LINE, color=LINE, width=0.5, layer=MARK)
    flow((5.67, y), (6.4, y))
    words(c, 3.38, 0.75, "a part of the feed, still cold", colour=REMOVED)
    y = 2.9                                                         # 4
    bed(c, 11.0, y)
    c.circle((8.6, y), 0.36, fill="#ffffff", color=REMOVED, width=1.6, layer=MAIN)
    flow((7.0, y), (8.2, y))
    flow((8.98, y), (10.3, y))
    c.path([(11.67, y), (12.5, y), (12.5, 1.5), (8.6, 1.5), (8.6, y - 0.4)], color=MADE, width=1.8, arrow="->")
    c.path([(8.6, y - 0.36), (8.6, y + 0.36)], color=MADE, width=1.4, dash="dotted", layer=MARK)
    flow((8.6, y + 0.38), (8.6, y + 0.98))
    words(c, 9.65, y + 0.35, "warm")
    words(c, 7.55, y + 0.35, "cold")
    words(c, 10.0, 0.75, "hot gas goes back along the feed", colour=MADE)
