"""T1, Chapter 4, notes. fig:rxb-history-lavoisier-line. The account of 1790 with the dotted line round the vessel and the gas."""

from _t1 import FIBRE, GREY, dotted_box, page, words
from _t1_04 import block

from chb.figlib import FULL, MAIN, figure

H = 2.9


@figure("t1-04-history-lavoisier-line", size=(FULL, H), kind="drawing",
        alt="A glass vessel with a brown liquid. A tube goes from it to a second vessel, which catches the gas. One dotted line goes round both. On the left stands 510 pounds at the beginning, on the right 510 pounds at the end.")
def way(c):
    page(c, FULL, H)
    c.circle((5.2, 2.6), 1.45, width=1.4, fill="white")
    c.segment((3.77, 2.35), (6.63, 2.35), color=FIBRE, width=1.2, layer=MAIN)
    for x, y in ((4.6, 1.75), (5.4, 1.55), (5.9, 1.95), (5.0, 2.1)):
        c.circle((x, y), 0.08, color=FIBRE, width=0.8, fill="white")
    c.path([(4.95, 4.0), (4.95, 5.2), (8.5, 5.2), (8.5, 4.2)], width=1.4)
    c.path([(5.45, 4.0), (5.45, 4.7), (8.0, 4.7), (8.0, 4.2)], width=1.4)
    block(c, 7.2, 1.2, 9.3, 4.2, GREY, 0.88, 1.4)
    words(c, 8.25, 2.7, "the gas")
    words(c, 5.2, 3.0, ["water, sugar,", "yeast"], line=0.42)
    dotted_box(c, 3.3, 0.7, 9.8, 5.75)
    words(c, 1.6, 3.2, ["510 pounds", "at the", "beginning"])
    words(c, 11.6, 3.2, ["510 pounds", "at the end,", "with the gas"])
    words(c, 6.55, 6.3, "one line round everything", colour="mutedtext")


