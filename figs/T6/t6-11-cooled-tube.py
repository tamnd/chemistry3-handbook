"""T6, Chapter 11, section 4. A tube with grains and a coolant round it, not to scale."""

# names
import math

from _t6 import BACK, MADE, REMOVED, TUBE, page, rect, says, tint, words
from _t6_09 import CLAY
from _t6_11 import grain, packed

from chb.figlib import FULL, figure
# end

H = 2.6


@figure("t6-11-cooled-tube", size=(FULL, H), kind="apparatus",
        alt="A tube cut open, not to scale, with grains in it and a coolant in a jacket round it. A enters on the left. The grains in the first third are drawn red. Red plain arrows show the heat that is made, blue wavy arrows the heat that goes through the wall into the coolant. A small drawing beside it shows the end of a bundle of many tubes.")
def way(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 1.5, 9.6, 2.5, 4.3
    rect(c, x0, y0 - 0.95, x1, y1 + 0.95, colour=REMOVED, width=1.2, fill=tint(REMOVED, 0.9), layer=BACK)
    rect(c, x0 - 0.4, y0, x1 + 0.4, y1, colour=None, width=0, fill="#ffffff", layer=BACK)
    for x, y in packed(x0, y0 + 0.02, x1, y1, 0.17):
        s = (x - x0) / (x1 - x0)
        warm = math.exp(-((s - 0.27) / 0.13) ** 2)
        grain(c, x, y, 0.17, colour=MADE if warm > 0.55 else "#D9826B" if warm > 0.12 else CLAY)
    for y in (y0, y1):
        c.segment((x0 - 0.4, y), (x1 + 0.4, y), color=TUBE, width=2.4)
    c.arrow((0.35, 3.4), (1.3, 3.4), width=1.6)
    c.arrow((9.75, 3.4), (10.6, 3.4), width=1.6)
    words(c, 0.7, 3.8, "A")
    for x in (2.6, 3.7, 4.8, 6.4, 8.2):
        for y, d in ((y1 + 0.08, 1), (y0 - 0.08, -1)):
            big = 0.66 if x < 5 else 0.42
            pts = [(x + 0.07 * math.sin(11 * i / 24 * big / 0.5), y + d * big * i / 24) for i in range(25)]
            c.path(pts, color=REMOVED, width=1.6, arrow="->")
    words(c, 3.7, 5.65, "the hill: heat is made here", colour=MADE)
    words(c, 7.6, 5.65, "coolant", colour=REMOVED)
    words(c, 5.5, 1.15, "Each slice gives its heat to the wall.")
    for q, r in ((12.1 + 0.41 * (i + 0.5 * (j % 2)), 3.5 + 0.355 * j) for j in range(-2, 3) for i in range(-3, 4)):
        if math.hypot(q - 12.1, r - 3.5) < 0.88:
            c.circle((q, r), 0.15, color=TUBE, width=1.2, fill="#ffffff")
    c.circle((12.1, 3.5), 1.1, color=REMOVED, width=1.6, fill=tint(REMOVED, 0.9), layer=BACK)
    words(c, 12.1, 2.05, "many tubes")
    says(c, 13.35, 0.35, "drawn, not to scale")
