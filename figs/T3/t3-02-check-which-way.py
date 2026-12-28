"""T3, Chapter 2, fig:hzx-check-which-way. One substance as a paste, a vapour, a dust and a pellet."""

from _t3 import BACK, GONE, MASS, WATER, page, tint, words
from _t3_02 import rect, specks
from chb.figlib import FULL, figure


@figure("t3-02-check-which-way", size=(FULL, 2.3), kind="drawing",
        alt="Four pictures side by side. A tube with a line of paste, a dish with dots of vapour above it, a small heap with a "
            "cloud of fine dots, and three thick round pellets that lie still.")
def views(c):
    page(c, FULL, 2.3)
    for x, t in ((1.75, "paste"), (5.05, "vapour"), (8.4, "dust"), (11.75, "pellet")):
        words(c, x, 0.5, t)
    for x in (3.4, 6.7, 10.1):
        c.segment((x, 0.4), (x, 5.5), color="light", width=0.8)
    c.polygon([(0.5, 2.0), (0.5, 3.1), (2.0, 2.8), (2.0, 2.3)], fill=tint(MASS, 0.7), color="ink", width=1.2)
    rect(c, 2.0, 2.4, 2.25, 2.7, "ink", MASS, 0.4, 1.0)
    c.path([(2.3, 2.55), (2.6, 2.5), (2.75, 2.2), (2.5, 1.9), (2.8, 1.6)], color=GONE, width=5)
    c.path([(4.0, 2.3), (4.15, 1.7), (5.95, 1.7), (6.1, 2.3)], color="ink", width=1.4)
    rect(c, 4.15, 1.72, 5.95, 2.0, None, WATER, 0.6, 0, layer=BACK)
    specks(c, 4.0, 2.5, 6.1, 5.2, 34, 4, r=0.06)
    c.polygon([(7.3, 1.7), (9.5, 1.7), (8.4, 2.6)], fill=tint(GONE, 0.55), color=GONE, width=1.1)
    specks(c, 7.1, 2.0, 9.7, 5.0, 110, 6, r=0.03, keep=lambda x, y: y > 2.75 - 0.82 * abs(x - 8.4) and y > 2.0)
    for px, py in ((11.1, 1.7), (12.1, 1.7), (11.6, 2.36)):
        c.rounded_rect(px - 0.42, py, px + 0.42, py + 0.6, 0.2, color=GONE, width=1.3, fill=tint(GONE, 0.5))
