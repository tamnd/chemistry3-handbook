"""T2, Chapter 8, fig:eqs-reflux-first-look. The top of a column with a condenser: one part out, two parts back."""

from _t2 import STILL, WATER
from _t2_08 import HEAVY, page, rect, words

from chb.figlib import FULL, figure


@figure("t2-08-reflux-first-look", size=(FULL, 2.75), kind="apparatus",
        alt="The top floor of a column. Three arrows of vapour rise to a condenser with cold water. From it one part of liquid goes "
            "out as the product and two parts go back onto the top floor.")
def views(c):
    page(c, FULL, 2.75)
    c.path([(2.0, 0.7), (2.0, 4.9), (5.0, 4.9), (5.0, 0.7)], color="ink", width=1.4)
    rect(c, 2.0, 1.7, 5.0, 2.35, colour=None, fill=HEAVY, k=0.6)
    for i in range(13):
        c.segment((2.05 + 0.235 * i, 1.7), (2.18 + 0.235 * i, 1.7), color="ink", width=2.0)
    words(c, 1.8, 2.0, "top floor", pos="left")
    for x in (2.6, 3.3, 4.0):
        c.arrow((x, 2.65), (x, 3.75), color=WATER, width=1.6)
    words(c, 1.8, 3.4, "3 parts", pos="left", colour=WATER)
    c.path([(3.3, 4.9), (3.3, 6.15), (6.6, 6.15)], color=WATER, width=1.8, arrow="->")
    rect(c, 6.6, 5.6, 9.2, 6.7, colour="ink", fill=WATER, k=0.85, width=1.4)
    words(c, 7.9, 6.15, "condenser")
    c.arrow((7.9, 5.6), (7.9, 3.55), color=STILL, width=1.8)
    c.arrow((7.9, 3.55), (11.0, 3.55), color=STILL, width=1.4)
    c.path([(7.9, 3.55), (7.9, 2.75), (4.6, 2.75), (4.6, 2.4)], color=STILL, width=2.8, arrow="->")
    words(c, 11.2, 3.55, ["1 part:", "the product"], pos="right", colour=STILL)
    words(c, 6.6, 2.35, "2 parts go back", colour=STILL, pos="right")
