"""T6, Chapter 7, section 1. Twelve visitors of a museum and the time that each one stays."""

from _t6 import GREY, TUBE, WRONG, page, rect, says, tint, words
from _t6_01 import person
from _t6_07 import FULL, figure

H = 3.1
STAY = (5, 10, 15, 20, 30, 40, 50, 60, 80, 110, 180, 240)                     # minutes, invented
MEAN = sum(STAY) / 12
assert (MEAN, sum(s < MEAN for s in STAY)) == (70, 8)


@figure("t6-07-crowd-at-a-museum", size=(FULL, H), kind="graph",
        alt="Twelve bars for twelve visitors who stay 5, 10, 15, 20, 30, 40, 50, 60, 80, 110, 180 and 240 minutes. A dashed line stands at the mean of 70 minutes. Eight of the twelve bars end before the line, and no bar ends at it.")
def way(c):
    page(c, FULL, H)
    x0, k = 1.4, 9.4 / 240
    for i, s in enumerate(STAY):
        y = 6.75 - 0.42 * i
        person(c, 0.85, y - 0.13, 0.27, colour=GREY)
        rect(c, x0, y - 0.12, x0 + k * s, y + 0.12, colour=TUBE, width=0.8, fill=tint(TUBE, 0.55))
        words(c, x0 + k * (76 if s == 60 else s) + 0.08, y, str(s), pos="right")
    c.segment((x0, 1.75), (x0, 7.05), width=1.0)
    c.segment((x0 + k * MEAN, 1.6), (x0 + k * MEAN, 7.05), color=WRONG, width=1.6, dash="dashed")
    words(c, x0 + k * MEAN, 1.3, "mean: 70 minutes", colour=WRONG)
    words(c, 9.1, 5.6, ["Eight of the twelve", "leave before the mean.", "Nobody stays for 70 minutes."])
    says(c, 13.3, 0.45, "invented, minutes in the museum")
