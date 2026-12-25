"""P5, Chapter 6, fig:nmd-shared. A rough map of a spectrum: owners on the left, a crowd on the right."""

from _p5 import GREY, SHAKE, page, tint
from _p5_06 import Axis

from chb.figlib import figure

OWNERS = ((3700, 3200, "O-H, N-H"), (3150, 2800, "C-H"), (2300, 2050, "triple"), (1800, 1600, "C=O, C=C"))


@figure("p5-06-shared-and-own", size=(5.3, 1.95), kind="map",
        alt="A scale from 4000 on the left to 500 on the right. Four separate boxes stand on the left: O-H and N-H at 3700 to 3200, C-H at 3150 to 2800, triple bonds at 2300 to 2050, C=O and C=C at 1800 to 1600. From 1500 to 500 lies one large box with bends and single bonds, marked as shared by the whole molecule.")
def shared(c):
    page(c, 5.3, 1.95)
    a = Axis(c, 0.6, 12.9, 4000, 500, 1.35)
    a.draw((4000, 3500, 3000, 2500, 2000, 1500, 1000, 500))
    for high, low, words in OWNERS:
        x, y = a(high), a(low)
        c.rounded_rect(x, 1.6, y, 2.9, 0.1, color=SHAKE, width=1.0, fill=tint(SHAKE, 0.85))
        middle = a(1800) if low == 1600 else (x + y) / 2                    # its words stay left of the dashed line
        c.text((middle, 3.0), r"\strut " + words, pos="above", size="small", gap=0)
    c.rounded_rect(a(1500), 1.6, a(500), 2.9, 0.1, color=GREY, width=1.0, fill=tint(GREY, 0.8))
    c.text((a(1000), 2.45), r"\strut bends, C-C, C-O", size="small")
    c.text((a(1000), 2.05), r"\strut all mixed", size="small")
    c.text((a(2800), 4.4), "each line has an owner")
    c.text((a(1000), 4.4), "shared by all")
    for low, high in ((1.35, 3.0), (3.5, 4.7)):
        c.segment((a(1550), low), (a(1550), high), color="light", width=0.9, dash="dashed")
