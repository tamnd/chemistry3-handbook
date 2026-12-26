"""S15, Chapter 1, fig:gra-check-two-boxes. Two boxes of screws with the same mass."""

from _s15 import GREY, ONE, TWO, page, pocket_scale
from _s15_01b import screw

from chb.figlib import WIDE, figure, tint

assert 600 / 2 == 3 * (600 / 6)


@figure("s15-01-check-two-boxes", size=(WIDE, 1.7), kind="drawing",
        alt="Two closed boxes on two scales, and each scale shows 600 g without the box. In front of the left box is a small screw of 2 g, in front of the right box a large screw of 6 g.")
def boxes(c):
    page(c, WIDE, 1.7)
    for x, colour, h, one in ((2.3, ONE, 0.75, "2 g"), (7.6, TWO, 1.25, "6 g")):
        top = pocket_scale(c, x, 0.65, "600 g", 2.8)
        c.path([(x - 1.0, top), (x + 1.0, top), (x + 1.0, top + 1.5), (x - 1.0, top + 1.5)], closed=True, width=0.9, fill=tint(colour, 0.85))
        c.path([(x - 1.1, top + 1.5), (x + 1.1, top + 1.5), (x + 1.1, top + 1.75), (x - 1.1, top + 1.75)], closed=True, width=0.9, fill=tint(colour, 0.7))
        c.text((x, top + 0.75), "screws")
        screw(c, x + 2.1, 1.1, h, GREY)
        c.text((x + 2.1, 0.7), one)
    c.text((5.4, 0.2), "the empty box is taken away", size="footnotesize", color="mutedtext")
