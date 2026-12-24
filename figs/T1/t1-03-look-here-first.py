"""T1, Chapter 3, Section 1. The one drawing of the chapter: a closed line, an arrow in, an arrow out, a store."""

from _t1 import GREY, MASS, arrow, page, tint, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 2.1


@figure("t1-03-look-here-first", size=(FULL, H), kind="drawing",
        alt="A closed dotted line round a box. In the box a grey part at the bottom is marked stored. One arrow crosses the line from the left into the box, with the word in. One arrow leaves the box and crosses the line to the right, with the word out.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    s.unit("box", 6.73, 2.75, "", w=3.6, h=2.6, colour="#FFFFFF", k=0.0)
    c.path([(4.93, 1.45), (8.53, 1.45), (8.53, 2.65), (4.93, 2.65)], closed=True, color=GREY, width=0.8, fill=tint(MASS, 0.65))
    c.path([(4.93, 1.45), (8.53, 1.45), (8.53, 4.05), (4.93, 4.05)], closed=True, width=1.3)
    words(c, 6.73, 2.05, "stored")
    arrow(c, [(1.6, 3.3), (4.93, 3.3)], width=2.2)
    arrow(c, [(8.53, 3.3), (11.9, 3.3)], width=2.2)
    words(c, 1.45, 3.3, "in", pos="left", size="large")
    words(c, 12.05, 3.3, "out", pos="right", size="large")
    s.around("box", pad=0.55)
    words(c, 9.35, 0.62, "the line: closed", pos="right", colour="#D9480F")
