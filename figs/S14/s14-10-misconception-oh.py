"""S14, Chapter 10, fig:ice-misconception-oh. The label hydrogen bond in a wrong place and in the right one."""

from _s14 import MARK, page
from _s14_10 import cross, dots, water

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from _s14_06 import tick


@figure("s14-10-misconception-oh", size=(FULL, 2.1), kind="drawing",
        alt="On the left one molecule of water with the label hydrogen bond at the thick line between O and H, and a red cross. On the right two molecules of water with the "
            "same label at the dotted line between them, and a green tick.")
def label(c):
    page(c, FULL, 2.1)
    c.text((0.3, 4.95), "(a)", pos="right", gap=0)
    c.text((5.9, 4.95), "(b)", pos="right", gap=0)
    c.segment((5.55, 0.4), (5.55, 4.95), color="light", width=1.0)
    p = (2.1, 1.9)
    h = water(c, p, 52.25, r=0.48, long=1.3, width=4.0, h=0.66)
    c.text((2.9, 4.5), "hydrogen bond", size="small")
    c.arrow((2.95, 4.25), ((p[0] + h[1][0]) / 2 + 0.15, 2.75), width=0.9)
    cross(c, (4.6, 1.5))
    a, b = (7.3, 2.0), (11.2, 2.0)
    h = water(c, a, 52.25, r=0.48, long=1.3, width=4.0)
    water(c, b, 0, r=0.48, long=1.3, width=4.0)
    dots(c, h[0], b, 0.32, 0.48, r=0.07, gap=0.22)
    ch.atom(c, b, "O", r=0.48)
    c.text((9.8, 4.5), "hydrogen bond", size="small", color=MARK)
    c.arrow((9.75, 4.25), (9.7, 2.2), color=MARK, width=0.9)
    tick(c, 12.85, 4.55, r=0.32)
    c.text((2.3, 0.45), "covalent, inside one molecule", size="small")
    c.text((9.6, 0.45), "between two molecules", size="small")
