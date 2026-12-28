"""T6, Chapter 8, summary. From a curve to a range."""

from _t6 import GREY, REAL, TANK, TUBE, WRONG, page, panel, rect, says, tint, words
from _t6_08 import BAG, FULL, figure, tanks_e

H = 2.9


@figure("t6-08-summary-curve-to-range", size=(FULL, H), kind="drawing",
        alt="From left to right: a curve. Three arrows lead to three cards: the sum over the ages, a row of tanks, a tube that smears. From them arrows lead to one number. Under the number stand four doubts: the zero, the flow, the missing tracer, who meets whom. They turn the number into a range, drawn as a bar.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 2.6, 3.0, 5.6, "a curve")
    c.path([(0.45, 3.1), (2.75, 3.1)], arrow="->", width=0.9)
    c.path([(0.45, 3.1), (0.45, 4.95)], arrow="->", width=0.9)
    c.path([(0.45 + 0.8 * i / 30, 3.1 + 2.0 * tanks_e(2.2, i / 30)) for i in range(81)], color=REAL, width=2.0)
    for k, (name, colour) in enumerate((("the sum over the ages", BAG), ("a row of tanks", TANK), ("a tube that smears", TUBE))):
        y = 6.15 - 1.55 * k
        c.rounded_rect(4.0, y - 0.45, 7.9, y + 0.45, 0.12, color=colour, width=1.4, fill=tint(colour, 0.9))
        words(c, 5.95, y, name)
        c.arrow((3.1, 4.1 + 0.5 * (1 - k)), (3.92, y), color=GREY, width=1.1)
        c.arrow((7.98, y), (8.85, 4.6 + 0.25 * (1 - k)), color=GREY, width=1.1)
    words(c, 9.6, 4.6, "a number")
    c.arrow((10.45, 4.6), (11.2, 4.6), color=GREY, width=1.1)
    rect(c, 11.35, 4.3, 13.1, 4.9, colour=REAL, width=1.6, fill=tint(REAL, 0.6))
    words(c, 12.22, 5.25, "a range")
    c.path([(6.0, 0.95), (13.1, 0.95), (13.1, 2.15), (6.0, 2.15)], closed=True, color=WRONG, width=1.1, dash="dashed")
    words(c, 9.55, 1.75, "the doubts: the zero, the flow,", colour=WRONG)
    words(c, 9.55, 1.3, "the missing tracer, who meets whom", colour=WRONG)
    c.arrow((10.8, 2.22), (10.8, 4.45), color=WRONG, width=1.3)
    says(c, 13.3, 0.3, "drawn, no scale")
