"""T6, Chapter 13, summary. Three vessels that change."""

from _t6 import A, LINE, TUBE, page, rect, says, scatter, words
from _t6_13 import bed, cell, growth, left, shine, through
from _vessels import tank

from chb.figlib import BACK, FULL, figure

H = 2.75


@figure("t6-13-summary-it-changes", size=(FULL, H), kind="story",
        alt="Three pictures with the number that decides below each. A bed whose grains get paler to the entrance: activity times k tau. A tank with green cells and a flow: growth rate against dilution rate. A layer of liquid lit from the left: the absorbance.")
def draw(c):
    page(c, FULL, H)
    rect(c, 0.6, 3.3, 4.0, 4.5, colour=TUBE, width=2.0, fill="#ffffff", layer=BACK)
    bed(c, 0.65, 3.35, 3.95, 4.45, lambda s: min(1.0, 0.1 + 1.3 * s), r=0.17)
    c.arrow((0.1, 3.9), (0.55, 3.9), color="ink", width=1.5)
    c.arrow((4.05, 3.9), (4.5, 3.9), color="ink", width=1.5)
    tank(c, 6.75, 2.75, w=2.2, h=2.2, level=0.75, left=0.0, reach=0.55, feed=0.0)
    for x, y in scatter(10, 5.75, 2.9, 7.75, 4.3, r=0.17, seed=6):
        if abs(x - 6.87) > 0.15:
            cell(c, x, y, 0.12, turn=4 * x)
    for i in range(60):
        rect(c, 10.0 + 0.05 * i, 2.85, 10.0 + 0.05 * (i + 1) + 0.005, 4.95, colour=None, width=0, fill=shine(through((i + 0.5) / 12, 5)), layer=BACK)
    rect(c, 10.0, 2.85, 13.0, 4.95, colour=LINE, width=1.4)
    for k in range(3):
        c.arrow((9.2, 3.3 + 0.6 * k), (9.9, 3.3 + 0.6 * k), color="#C98A00", width=1.8)
    for x, top, sign, lines in ((2.3, "grains grow old", r"$a\,k\tau$", ["how many chances", "are left today"]), (6.75, "cells grow and leave", r"$\mu$ against $D_\mathrm{dil}$", ["does growth keep up", "with the flow"]), (11.3, "light is used up", r"$A = \varepsilon\,c\,b$", ["how much of the", "light is caught"])):
        words(c, x, 6.3, top)
        words(c, x, 2.05, sign)
        words(c, x, 1.15, lines, colour="mutedtext")
    says(c, 13.35, 0.2, "drawn, not to scale")
