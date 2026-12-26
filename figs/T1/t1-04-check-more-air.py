"""T1, Chapter 4, Section 4. fig:rxb-check-more-air. Two boilers with two readings of the oxygen."""

from _t1 import GREY, arrow, page, tint, words
from _t1_04 import flame

from chb.figlib import FULL, MAIN, figure

H = 2.6


@figure("t1-04-check-more-air", size=(FULL, H), kind="drawing",
        alt="Two boilers that look the same, each with a flame, a chimney and a meter on the chimney. The first meter shows 2 percent of oxygen in the dry gas, the second one 8 percent. An arrow of air with a question mark goes into each boiler.")
def way(c):
    page(c, FULL, H)
    for x0, n in ((0.3, 2), (7.0, 8)):
        c.path([(x0 + 1.4, 0.7), (x0 + 3.9, 0.7), (x0 + 3.9, 3.0), (x0 + 3.0, 3.0), (x0 + 3.0, 6.1), (x0 + 2.2, 6.1), (x0 + 2.2, 3.0), (x0 + 1.4, 3.0)],
               closed=True, color=GREY, width=1.3, fill=tint(GREY, 0.92))
        c.segment((x0 + 1.75, 1.05), (x0 + 3.55, 1.05), width=1.8)
        for k in range(3):
            flame(c, x0 + 2.05 + 0.6 * k, 1.1, 1.3, 0.6)
        arrow(c, [(x0 + 0.35, 1.9), (x0 + 1.3, 1.9)], width=1.8)
        words(c, x0 + 0.6, 3.25, "air: ?")
        c.segment((x0 + 2.6, 5.2), (x0 + 3.8, 5.2), width=1.4, layer=MAIN)
        c.rounded_rect(x0 + 3.8, 4.5, x0 + 5.9, 5.9, 0.12, width=1.3, fill="white")
        words(c, x0 + 4.85, 5.2, rf"{n}\,\%", size="large")
        words(c, x0 + 4.85, 3.9, "oxygen, dry", colour="mutedtext")
