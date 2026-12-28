"""T3, Chapter 7, fig:cgr-problem-label-with-two-percents. Problem: one label with two numbers for the part from plants."""

from _t3 import FILL, GREY, MARK, page, words
from _t3_07 import YOUNG, bottle

from chb.figlib import FULL, figure


@figure("t3-07-problem-label-with-two-percents", size=(FULL, 2.6), kind="drawing",
        alt="A bottle beside a large label. The label says: plastic from plants, 20 percent or 31 percent.")
def views(c):
    page(c, FULL, 2.6)
    bottle(c, 2.4, 0.6, 5.4, colour=YOUNG)
    c.polygon([(1.4, 1.6), (3.4, 1.6), (3.4, 3.2), (1.4, 3.2)], fill="white", color=YOUNG, width=0.8, layer=MARK)
    for y in (2.0, 2.4, 2.8):
        c.segment((1.6, y), (3.2, y), color=GREY, width=0.9, layer=MARK)
    c.segment((3.4, 3.2), (5.6, 5.9), color=GREY, width=0.6)
    c.segment((3.4, 1.6), (5.6, 0.7), color=GREY, width=0.6)
    c.polygon([(5.6, 0.7), (12.8, 0.7), (12.8, 5.9), (5.6, 5.9)], fill="white", color=YOUNG, width=1.2, layer=FILL)
    words(c, 9.2, 5.2, "how much of this plastic")
    words(c, 9.2, 4.7, "comes from plants?")
    words(c, 7.6, 3.2, "20\\%", size="Large", colour=YOUNG)
    words(c, 10.8, 3.2, "31\\%", size="Large", colour=YOUNG)
    words(c, 9.2, 3.2, "or", colour="mutedtext")
    words(c, 9.2, 1.6, "both are right", colour="mutedtext")
