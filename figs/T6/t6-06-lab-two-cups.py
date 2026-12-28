"""T6, Chapter 6, fig:rwy-lab-two-cups. The tray of the home lab: a small and a large open cup with warm water, a thermometer, a jug and a watch."""

from _t6 import GREY, MADE, page, rect, says, tint, words
from _t6_06 import glass

from chb.figlib import FULL, figure


@figure("t6-06-lab-two-cups", size=(FULL, 2.8), kind="drawing",
        alt="On a flat tray stand a small open cup with 50 mL and a large open cup with 400 mL of warm water. Both have a label "
            "with the words LAB, do not drink. A thermometer stands in the large cup, and an arrow shows that it goes to the small "
            "one next. Beside the tray are a jug with the words 45 degrees at most, and a clock.")
def views(c):
    page(c, FULL, 2.8)
    W1 = tint(MADE, 0.8)
    c.path([(0.5, 2.0), (0.5, 1.55), (8.9, 1.55), (8.9, 2.0)], color="ink", width=1.8)
    words(c, 4.7, 1.15, "tray", colour="mutedtext")
    for x, w, h, lv, n, up in ((2.0, 1.1, 1.35, 0.8, "50 mL", 3.35), (6.4, 2.3, 3.0, 2.4, "400 mL", 5.0)):
        rect(c, x - w / 2, 1.62, x + w / 2, 1.62 + lv, colour=None, width=0, fill=W1)
        c.path([(x - w / 2 - 0.08, 1.62 + h), (x - w / 2, 1.6), (x + w / 2, 1.6), (x + w / 2 + 0.08, 1.62 + h)], color="ink", width=1.6)
    words(c, 2.0, 3.35, "50 mL")
    words(c, 4.35, 3.0, "400 mL")
    glass(c, 6.4, 2.3, 3.9, 0.6, MADE, r=0.1)
    rect(c, 5.55, 3.05, 6.2, 3.75, colour=GREY, width=0.8, fill="#ffffff")
    rect(c, 1.7, 1.75, 2.3, 2.25, colour=GREY, width=0.8, fill="#ffffff")
    words(c, 5.875, 3.4, "LAB")
    words(c, 2.0, 2.0, "LAB")
    c.path([(6.0, 5.9), (4.9, 6.3), (3.2, 5.9), (2.2, 4.0)], arrow="->", color=GREY, width=1.2)
    words(c, 2.0, 6.55, ["one thermometer,", "small cup first"])
    c.path([(10.0, 4.4), (10.0, 1.6), (11.9, 1.6), (11.9, 4.4)], color="ink", width=1.6)
    rect(c, 10.05, 1.65, 11.85, 3.6, colour=None, width=0, fill=W1)
    c.path([(11.9, 3.9), (12.5, 3.7), (12.5, 2.6), (11.9, 2.4)], color="ink", width=1.6)
    words(c, 11.0, 2.8, ["45 °C", "at most"], colour=MADE)
    words(c, 11.0, 1.15, "jug, for an adult", colour="mutedtext")
    c.circle((11.0, 5.75), 0.62, color="ink", width=1.4)
    c.path([(11.0, 6.17), (11.0, 5.75), (11.35, 5.75)], color="ink", width=1.4)
    words(c, 11.95, 5.75, ["each", "5 min"], pos="right", gap=0)
    says(c, 13.2, 0.35, "drawn by us, not to scale")
