"""T1, Chapter 6, the opening. Two glasses on one table: the one with ice is wet on the outside, the other is dry."""

from _t1 import page
from _t1_06 import WATER, drop, glass, rect, tint, words

from chb.figlib import FULL, figure

H = 3.0


@figure("t1-06-opening-two-glasses", size=(FULL, H), kind="drawing",
        alt="Two glasses on one table. The left glass holds water and pieces of ice. Its outer wall is covered with drops, and it stands in a small puddle. The right glass holds water from the tap without ice, and its outer wall is dry.")
def way(c):
    page(c, FULL, H)
    rect(c, 0.5, 0.95, 12.96, 1.35, width=1.0, fill=tint("#8A6D3B", 0.6))
    for x in (1.3, 11.8):
        c.path([(x, 0.95), (x, 0.1)], width=1.0)
        c.path([(x + 0.35, 0.95), (x + 0.35, 0.1)], width=1.0)
    c.path([(2.75, 1.36), (2.95, 1.47), (6.05, 1.47), (6.3, 1.36)], closed=True, color=WATER, width=0.8, fill=tint(WATER, 0.7))
    glass(c, 3.3, 1.42, 2.4, 4.3, 0.76, ice=3, wet=True)
    glass(c, 8.0, 1.36, 2.4, 4.3, 0.76)
    for x, y in ((3.44, 1.62), (5.5, 1.7)):
        drop(c, x, y, 0.09, run=True)
    words(c, 4.5, 6.9, ["water and ice"])
    words(c, 9.2, 6.9, ["water from the tap, one hour old"])
    words(c, 2.95, 4.6, "wet", pos="left", colour=WATER)
    words(c, 10.6, 4.6, "dry", pos="right", colour="mutedtext")
