"""T6, Chapter 12, Section 12.2, check. Which tank waits for the gas?."""

# names
from _t6 import GREY, LINE, TANK, page, panel, rect, says, tint, words

from chb.figlib import FULL, figure
# end

H = 1.75


@figure("t6-12-check-narrow-gate", size=(FULL, H), kind="drawing",
        alt="Three tanks, each with two bars. The upper bar, what the water could hold, is full length each time. The lower bar, what is there, is nearly as long for P, half as long for Q, and a short stub for R.")
def way(c):
    page(c, FULL, H)
    for i, (name, share) in enumerate((("P", 0.96), ("Q", 0.49), ("R", 0.05))):
        x = 1.95 + 4.0 * i
        words(c, x + 1.6, 4.05, name)
        rect(c, x, 2.75, x + 3.2, 3.35, colour=GREY, width=1.2, fill=tint(GREY, 0.85))
        rect(c, x, 1.75, x + 3.2 * share, 2.35, colour=TANK, width=1.2, fill=tint(TANK, 0.45))
        c.segment((x, 1.5), (x, 3.55), color=LINE, width=1.2)
    words(c, 0.1, 3.05, "could hold", pos="right")
    words(c, 0.1, 2.05, "is there", pos="right")
    c.segment((1.95, 1.05), (5.15, 1.05), color=LINE, width=1.0)
    for x in (1.95, 5.15):
        c.segment((x, 0.95), (x, 1.15), color=LINE, width=1.0)
    words(c, 3.55, 0.72, "8.3 mg/L")
    says(c, 13.35, 0.3, "invented, all bars to one scale")
