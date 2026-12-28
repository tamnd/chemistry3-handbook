"""T6, Chapter 1, section 3. A slice of a tube with its balance."""

from _t6 import A, MARK, TUBE, page, rect, words
from _t6_01 import FULL, figure
from _vessels import tube

H = 2.5


@figure("t6-01-one-slice", size=(FULL, H), kind="drawing",
        alt="A tube whose colour fades from left to right. One thin slice is marked and drawn large above. The volume flow times c goes in at its left side, the volume flow times a slightly smaller c goes out at its right side, and the rate times the small volume is used up inside.")
def way(c):
    page(c, FULL, H)
    tube(c, 2.0, 0.85, length=9.4, h=0.9)
    x0, x1 = 5.5, 5.9
    rect(c, x0, 0.4, x1, 1.3, colour="ink", width=1.4, layer=MARK)
    rect(c, 5.0, 2.9, 7.2, 5.5, colour="ink", width=1.6, fill="#D7C6F2")
    c.segment((x0, 1.3), (5.0, 2.9), color="mutedtext", width=0.8, dash="dotted")
    c.segment((x1, 1.3), (7.2, 2.9), color="mutedtext", width=0.8, dash="dotted")
    c.arrow((3.4, 4.2), (4.9, 4.2), color=A, width=1.4)
    c.arrow((7.3, 4.2), (8.8, 4.2), color=A, width=1.4)
    words(c, 2.4, 4.2, [r"in", r"$\dot V c$"], colour=A, line=0.5)
    words(c, 10.6, 4.2, [r"out, a little less", r"$\dot V\,(c + \mathrm{d}c)$"], colour=A, line=0.5)
    words(c, 6.1, 4.2, ["used up", r"$r\,\mathrm{d}V$"], line=0.5)
    words(c, 6.1, 5.85, "one slice, seen large", colour="mutedtext")
    words(c, 12.6, 1.65, "tube", colour=TUBE)
