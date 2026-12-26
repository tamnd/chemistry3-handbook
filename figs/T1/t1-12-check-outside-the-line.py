"""T1, Chapter 12, Section 5, for question 1. A dairy with its line and nine arrows, all in one colour. The answer is not here."""

from _t1 import MASS, arrow, dotted_box, page
from _t1_12 import WATER, rect, tint, wave, words

from chb.figlib import FULL, figure

H = 3.4


@figure("t1-12-check-outside-the-line", size=(FULL, H), kind="drawing",
        alt="A dairy with a dotted line round it and nine arrows across the line. From the left come milk, current, gas and empty cartons. To the right go full cartons, waste water to the sewage plant of the town, and the noise of the trucks at night. Up goes flue gas. Down goes warm water into a brook.")
def way(c):
    page(c, FULL, H)
    dotted_box(c, 4.6, 2.2, 8.4, 6.7)
    rect(c, 5.1, 2.6, 7.9, 5.0, colour=MASS, fill=tint(MASS, 0.75))
    c.path([(4.95, 5.0), (6.5, 5.95), (8.05, 5.0)], closed=True, color=MASS, fill=tint(MASS, 0.55))
    rect(c, 7.1, 5.55, 7.5, 6.35, colour=MASS, fill=tint(MASS, 0.75))
    words(c, 6.5, 3.8, "dairy")
    for y, name in ((6.1, "milk"), (5.1, "current"), (4.1, "gas"), (3.1, "empty cartons")):
        arrow(c, [(2.75, y), (4.95, y)], "mass")
        words(c, 2.65, y, name, pos="left", gap=1)
    for y, lines in ((5.6, ["full cartons"]), (4.2, ["waste water to the", "sewage plant of the town"]), (2.9, ["noise of the trucks", "at night"])):
        arrow(c, [(8.1, y), (9.25, y)], "mass")
        words(c, 9.35, y, lines, pos="right", gap=1)
    arrow(c, [(7.3, 6.4), (7.3, 7.55)], "mass")
    words(c, 7.3, 7.9, "flue gas")
    arrow(c, [(6.5, 2.5), (6.5, 1.15)], "mass")
    words(c, 6.7, 1.65, "warm water", pos="right", gap=1)
    c.path(wave(3.6, 9.4, 0.85), color=WATER, width=2.6)
    words(c, 9.6, 0.85, "brook", pos="right", gap=1, colour="mutedtext")
