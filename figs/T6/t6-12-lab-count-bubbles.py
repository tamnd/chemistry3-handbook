"""T6, Chapter 12, Section 12.7. Sixty invented bubbles to measure."""

from _t6 import GREY, LINE, page, says, words
from _t6_12 import crowd, liquid

from chb.figlib import FULL, figure

H = 3.35


@figure("t6-12-lab-count-bubbles", size=(FULL, H), kind="drawing",
        alt="A picture of sixty round bubbles in two halves of thirty, with diameters between 1 and 6 millimetres, and a scale bar of 5 millimetres below.")
def way(c):
    page(c, FULL, H)
    s = 0.3
    left = [1] * 7 + [1.5] * 7 + [2] * 6 + [2.5] * 4 + [3] * 2 + [4] * 2 + [5, 6]
    right = [1] * 6 + [1.5] * 8 + [2] * 6 + [2.5] * 4 + [3] * 3 + [4] * 2 + [5]
    for x0, sizes, seed, name in ((0.2, left, 5, "left half"), (6.85, right, 14, "right half")):
        liquid(c, x0, 1.35, x0 + 6.45, 7.7)
        for x, y, r in crowd([s * d / 2 for d in sizes], x0 + 0.1, 1.45, x0 + 6.35, 7.6, seed=seed, gap=1.15):
            c.circle((x, y), r, fill="#ffffff", color=LINE, width=0.7)
        words(c, x0 + 3.2, 8.05, name)
    c.segment((6.75, 1.35), (6.75, 7.7), color=GREY, width=1.2, dash="dashed")
    c.segment((0.3, 0.7), (0.3 + 5 * s, 0.7), color=LINE, width=2.2)
    for x in (0.3, 0.3 + 5 * s):
        c.segment((x, 0.55), (x, 0.85), color=LINE, width=1.4)
    words(c, 0.45 + 5 * s, 0.7, "5 mm in the picture", pos="right")
    says(c, 13.35, 0.4, "invented, all bubbles to one scale")
