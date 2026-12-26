"""T1, Chapter 4, Section 4. fig:rxb-chimney-as-instrument. One reading in the chimney gives the air."""

from _t1 import GREY, MASS, arrow, page, tint, words
from _t1_04 import flame
from _t1_ideas import box, link
from _t1_numbers import flue

from chb.figlib import FULL, MAIN, figure

H = 3.2
E = 0.895 * 0.04 / (0.21 - 0.04)
assert round(E, 2) == 0.21 and abs(flue(E)[0] - 0.04) < 1e-4


@figure("t1-04-chimney-as-instrument", size=(FULL, H), kind="drawing",
        alt="A boiler with a flame and a chimney. Air and gas come in from the left, and nobody measured them. A thin tube goes from the chimney to a meter that shows 4 percent of oxygen in the dry gas. From the meter an arrow leads to the words 21 percent of excess air.")
def way(c):
    page(c, FULL, H)
    c.path([(2.9, 0.6), (6.3, 0.6), (6.3, 3.4), (5.9, 3.4), (5.9, 7.6), (4.9, 7.6), (4.9, 3.4), (2.9, 3.4)], closed=True, color=GREY, width=1.4,
           fill=tint(GREY, 0.92))
    for x in (3.6, 4.1, 4.6, 5.1):
        flame(c, x, 1.1, 1.3, 0.6)
    c.segment((3.3, 1.05), (5.4, 1.05), width=2.0)
    arrow(c, [(1.75, 2.5), (2.8, 2.5)], width=2.0)
    words(c, 1.65, 2.5, "air: ?", pos="left")
    arrow(c, [(1.75, 1.2), (2.8, 1.2)], colour="#0F766E", width=1.4)
    words(c, 1.65, 1.2, "gas: ?", pos="left")
    for x in (5.2, 5.6):
        c.path([(x, 3.9), (x - 0.12, 4.6), (x + 0.12, 5.3), (x, 5.9)], color=MASS, width=1.0, arrow="->")
    c.path([(5.4, 6.6), (8.0, 6.6)], width=1.6, layer=MAIN)
    c.rounded_rect(8.0, 5.7, 12.9, 7.5, 0.15, width=1.4, fill="white")
    words(c, 10.45, 6.9, r"4\,\%", size="large")
    words(c, 10.45, 6.2, "oxygen, dry gas", colour="mutedtext")
    a = (10.45, 6.6, 4.9, 1.8)
    b = box(c, 10.45, 3.2, 4.9, 1.5, [r"21\,\% excess air:", "1.21 times the needed air"], colour=MASS, strong=True)
    link(c, a, b, "one formula", side=1)
