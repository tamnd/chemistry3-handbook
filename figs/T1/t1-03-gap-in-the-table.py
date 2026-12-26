"""T1, Chapter 3, Section 6. 1000 kg in, 962 kg out: three places where the 38 kg can be."""

from _t1 import GONE, GREY, WATER, arrow, dotted_box, page, tint, words
from _t1_03 import FILL

from chb.figlib import FULL, figure

H = 2.65
assert 1000 - 962 == 38


@figure("t1-03-gap-in-the-table", size=(FULL, H), kind="drawing",
        alt="A tank with a dotted line round it. An arrow with 1000 kg goes in, and an arrow with 962 kg goes out. Three places have a question: 1, two levels in the tank, one from the morning and a higher one from the evening, with the word stored. 2, a grey dashed arrow with a question mark that leaves the tank below, a missing arrow. 3, a round meter on the arrow out, a wrong number.")
def way(c):
    page(c, FULL, H)
    x0, x1, y0 = 5.0, 8.2, 2.1
    c.path([(x0, y0), (x1, y0), (x1, y0 + 1.6), (x0, y0 + 1.6)], closed=True, color=None, fill=tint(WATER, 0.75), layer=FILL)
    c.path([(x0, y0 + 1.6), (x1, y0 + 1.6), (x1, y0 + 2.1), (x0, y0 + 2.1)], closed=True, color=None, fill=tint(WATER, 0.45), layer=FILL)
    c.segment((x0, y0 + 1.6), (x1, y0 + 1.6), color=WATER, width=1.0, dash="dashed")
    c.segment((x0, y0 + 2.1), (x1, y0 + 2.1), color=WATER, width=1.3)
    c.path([(x0, y0 + 2.7), (x0, y0), (x1, y0), (x1, y0 + 2.7)], width=1.4)
    words(c, 6.6, y0 + 1.85, "evening")
    words(c, 6.6, y0 + 1.25, "morning")
    arrow(c, [(1.5, 4.75), (5.4, 4.75), (5.4, 4.4)])
    words(c, 2.5, 5.05, "1000 kg")
    arrow(c, [(x1, 2.6), (13.0, 2.6)])
    words(c, 12.2, 2.9, "962 kg")
    c.circle((10.3, 2.6), 0.5, width=1.3, fill="white")
    c.segment((10.3, 2.6), (10.62, 2.86), width=1.6, color=GONE)
    arrow(c, [(6.0, y0), (6.0, 0.55)], colour=GREY, dash="dashed")
    words(c, 6.3, 0.75, "?", pos="right")
    dotted_box(c, 4.3, 1.45, 8.9, 5.35)
    for n, x, y, t in ((1, 6.05, 6.1, "stored inside?"), (2, 0.7, 0.9, "an arrow that nobody drew?"), (3, 9.95, 3.75, "a wrong number?")):
        c.circle((x - 0.35, y), 0.26, fill=tint(GREY, 0.8), width=0.9)
        words(c, x - 0.35, y, str(n))
        words(c, x, y, t, pos="right")
