"""A3, Chapter 10: analysers side by side."""

import math

from _a3_10 import ANALYTE, INK, METAL, page, rod, table
from chb.figlib import FULL, figure


@figure("a3-10-analysers-side-by-side", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="A table of three analysers with a small drawing of each. Rods read a stable way, tell whole units apart, see one mass "
            "at a time and are small and cheap. A tube with a mirror reads the time, has a resolution of some thousands and more, "
            "and sees all ions in microseconds. A trap reads the frequency of a swing, has 60,000 to 280,000, sees all ions and "
            "needs up to a second.")
def analysers_side_by_side(c):
    page(c, FULL, 3.3)
    wide = [2.75, 3.3, 3.5, 3.4]
    table(c, 0.25, 5.95, wide, [["", "rods", "tube with a mirror", "trap"], ["it reads", "a stable way", "the time of a flight", ["the frequency", "of a swing"]],
          ["resolution", ["whole units,", "about 1000 at 200"], "several thousand", ["60,000", "to 280,000"]], ["it sees", ["one mass", "at a time"], "all ions of a push", "all ions in the trap"],
          ["one look takes", ["thousandths", "of a second"], ["some 10 millionths", "of a second"], "up to 0.8 s"], ["you pay with", "the names you miss", "a long, clean tube", "time and money"]], row=0.58)
    for s in (0.42, -0.42):
        rod(c, 3.55, 5.75, 7.05 + s, 0.24)
    c.path([(3.4 + 2.5 * t / 60, 7.05 + 0.14 * math.sin(t / 3.2)) for t in range(61)], color=ANALYTE, width=1.4)
    c.rounded_rect(6.45, 6.5, 9.6, 7.6, 0.12, color=METAL, width=0.9)
    c.path([(6.6, 7.35), (8.75, 7.25), (9.2, 7.05), (8.75, 6.85), (6.6, 6.75)], color=ANALYTE, width=1.4)
    for x in (8.7, 8.95, 9.2, 9.45):
        for a, b in ((6.55, 6.72), (7.38, 7.55)):
            c.segment((x, a), (x, b), color=INK, width=1.4)
    c.path([(10.1 + 2.8 * t / 40, 7.05 + 0.3 * math.sin(math.pi * t / 40)) for t in range(41)], color=INK, width=0.9)
    c.path([(10.1 + 2.8 * t / 40, 7.05 - 0.3 * math.sin(math.pi * t / 40)) for t in range(41)], color=INK, width=0.9)
    c.path([(10.65 + 1.7 * t / 160, 7.05 + 0.5 * math.sin(t / 5)) for t in range(161)], color=ANALYTE, width=1.2)
