"""T1, Chapter 8, Section 1. The work of pushing a piece of water over the line."""

from _t1 import LINE, MARK, WATER, page, words
from _t1_08 import PALE, rect

from chb.figlib import FULL, figure

H = 2.0


@figure("t1-08-pushing-in-pushing-out", size=(FULL, H), kind="drawing",
        alt="A pipe with water that leads over a dotted line into a box. A darker piece of the water, with the length l and the end face A, is about to cross the line. The water behind it pushes with the force pressure times area. Below it stands: work is p A times l, and that is p times V.")
def way(c):
    page(c, FULL, H)
    y0, y1 = 2.35, 3.55
    rect(c, 0.6, y0, 9.4, y1, colour=None, fill=PALE)
    rect(c, 9.4, 1.55, 12.9, 4.35, colour=None, fill=PALE)
    c.path([(0.6, y1), (9.4, y1), (9.4, 4.35), (12.9, 4.35)], width=1.4)
    c.path([(0.6, y0), (9.4, y0), (9.4, 1.55), (12.9, 1.55)], width=1.4)
    rect(c, 5.0, y0, 7.9, y1, colour=WATER, width=1.4, fill="#7FB0DC")
    c.path([(8.35, 1.2), (8.35, 4.7)], color=LINE, width=1.7, dash="dotted", layer=MARK)
    words(c, 8.35, 4.9, "the line", colour=LINE)
    words(c, 11.15, 2.95, "inside the box")
    c.arrow((2.6, 2.95), (4.95, 2.95), width=2.2)
    words(c, 2.45, 2.95, "force $pA$", pos="left")
    words(c, 6.45, 2.95, "$V = A\\,l$")
    c.arrow((5.0, 3.95), (7.9, 3.95), width=0.9, both=True)
    words(c, 6.45, 4.2, "$l$")
    c.segment((5.0, y0 - 0.45), (5.0, y0), width=0.7)
    words(c, 5.0, y0 - 0.65, "area $A$")
    words(c, 6.73, 0.7, "work $= pA \\times l = pV$")
