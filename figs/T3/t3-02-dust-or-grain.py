"""T3, Chapter 2, fig:hzx-dust-or-grain. One grain of 1 mm, the same mass as dust, and the times of the fall."""

from _t3 import GONE, page, says, tint, words
from _t3_02 import specks
from chb.figlib import FULL, figure


@figure("t3-02-dust-or-grain", size=(FULL, 3.1), kind="drawing",
        alt="Left, one large grain falls to the floor with an arrow. The words say 1 millimetre, half a second. Right, a cloud of "
            "small dots hangs in the air, a few of the million pieces. The words say 0.01 millimetres, 8 minutes. Under it stands a"
            " line for pieces of 0.001 millimetres, 14 hours.")
def views(c):
    page(c, FULL, 3.1)
    c.segment((0.6, 1.9), (12.9, 1.9), color="ink", width=1.8)
    c.circle((3.1, 5.7), 0.95, fill=tint(GONE, 0.5), color=GONE, width=1.4)
    c.arrow((3.1, 4.6), (3.1, 2.1), color="ink", width=1.4)
    specks(c, 7.4, 2.4, 12.4, 6.7, 150, 7, r=0.05)
    for a in (8.2, 9.9, 11.6):
        c.arrow((a, 2.95), (a, 2.45), color="ink", width=1.0)
    words(c, 4.4, 3.4, ["1.5 m in", "half a second"], pos="right")
    words(c, 3.1, 7.1, "one grain of 1 mm")
    words(c, 9.9, 7.1, "the same mass in pieces of 0.01 mm")
    words(c, 9.9, 1.4, "1.5 m in 8 minutes")
    words(c, 9.9, 0.7, "pieces of 0.001 mm: 14 hours")
    says(c, 4.6, 0.7, "computed for still air")
